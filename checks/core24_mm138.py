"""Solve all 138 Maros-Meszaros problems with Core 24 QP and judge every answer with a separate checker.

Run inside the wstiger-cpp-kernels-public repository after building core24_qp into build-qp.
usage: core24_mm138.py [problem names]
"""
import collections
import glob
import math
import multiprocessing
import os
import sys
import tempfile
import time
import warnings

for v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ[v] = "1"
import numpy as np
import qpsolvers
import scipy.io
import scipy.sparse as sp

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from release import checkout

URL = "https://github.com/qpsolvers/maros_meszaros_qpbenchmark.git"
COMMIT = "afa738d9a66aca7f5ae223034c72f2e9c6866aff"
SOLVED = {1.0: 138, 1e-3: 137, 1e-6: 134, 1e-9: 122}  # published for v6.15
LIMIT = 300.0


def load(path):
    """The benchmark's own conversion: l <= Cx <= u becomes Gx <= h and Ax = b, with bounds on x kept apart."""
    m = scipy.io.loadmat(path)
    P, C = m["P"].astype(float).tocsc(), m["A"].astype(float).tocsc()
    q, lo, up = (m[k].T.flatten().astype(float) for k in ("q", "l", "u"))
    for v in (lo, up):
        v[v > 9e19], v[v < -9e19] = np.inf, -np.inf
    n = q.size
    C, lb, ub, lo, up = C[:-n], lo[-n:], up[-n:], lo[:-n], up[:-n]
    eq = up - lo < 1e-10
    A, b = C[np.flatnonzero(eq)], up[eq]
    R = C[np.flatnonzero(~eq)]
    G, h = sp.vstack([R, -R], format="csc"), np.hstack([up[~eq], -lo[~eq]])
    G, h = G[np.flatnonzero(h < np.inf)], h[h < np.inf]
    return qpsolvers.Problem(P, q, G if h.size else None, h if h.size else None,
                             A if b.size else None, b if b.size else None, lb, ub)


def prod(a, b):
    """Return p and e with p + e equal to a * b exactly (Dekker)."""
    p = a * b
    s, t = 134217729.0 * a, 134217729.0 * b
    ah, bh = s - (s - a), t - (t - b)
    al, bl = a - ah, b - bh
    return p, ((ah * bh - p) + ah * bl + al * bh) + al * bl


def rows(M, x, extra):
    """Correctly rounded entries of M x + the vectors in extra."""
    M = sp.csr_matrix(M)
    p, e = prod(M.data, x[M.indices])
    both = np.column_stack([p, e]).ravel().tolist()
    at = (2 * M.indptr).tolist()
    more = list(zip(*[v.tolist() for v in extra]))
    return np.array([math.fsum(both[at[i]:at[i + 1]] + list(more[i])) for i in range(M.shape[0])])


def exact(problem, s):
    """Worst primal residual, dual residual and gap, from the problem data and the returned point alone."""
    P, q, G, h, A, b, lb, ub = problem.unpack()
    x, zb = s.x, s.z_box
    low, high = np.minimum(zb, 0), np.maximum(zb, 0)
    if (s.z is not None and s.z.size and s.z.min() < 0) or low[np.isinf(lb)].any() or high[np.isinf(ub)].any():
        return math.inf, math.inf, math.inf
    primal = [0.0, (lb - x).max(), (x - ub).max()]
    dual = [(P, x)]
    gap = []
    if G is not None:
        primal.append(rows(G, x, [-h]).max())
        dual.append((G.T, s.z))
        gap += prod(h, s.z)
    if A is not None:
        primal.append(np.abs(rows(A, x, [-b])).max())
        dual.append((A.T, s.y))
        gap += prod(b, s.y)
    stacked, point = sp.hstack([M for M, _ in dual], format="csr"), np.concatenate([v for _, v in dual])
    K = sp.coo_matrix(P)
    a, e = prod(K.data, x[K.col])
    gap += [*prod(a, x[K.row]), *prod(e, x[K.row]), *prod(q, x)]
    f, g = np.isfinite(lb), np.isfinite(ub)
    gap += [*prod(lb[f], low[f]), *prod(ub[g], high[g])]
    return (float(max(primal)), float(np.abs(rows(stacked, point, [q, zb])).max()),
            abs(math.fsum(v for part in gap for v in part.tolist())))


def job(task):
    path, tol = task
    warnings.filterwarnings("ignore")
    from core24_qp import core24_solve_problem
    problem, t = load(path), time.time()
    s = core24_solve_problem(problem, time_limit=LIMIT, **({} if tol == 1.0 else {"eps_abs": tol, "eps_rel": 0.0}))
    took = time.time() - t
    ok = False
    if s.found:
        public = (s.primal_residual(), s.dual_residual(), s.duality_gap())
        ok = max(public) < tol and max(exact(problem, s)) < tol
    return os.path.basename(path)[:-4], tol, bool(s.found), ok, took


def main():
    repo = os.getcwd()
    sys.path.insert(0, os.path.join(repo, "core24_qp", "src"))
    lib = [f for f in glob.glob(os.path.join(repo, "build-qp", "libcore24_qp.*")) if f.endswith((".so", ".dylib"))]
    os.environ["CORE24_QP_LIB"] = lib[0]
    with tempfile.TemporaryDirectory() as d:
        bench = os.path.join(d, "mm")
        checkout(URL, COMMIT, bench)
        files = sorted(glob.glob(os.path.join(bench, "data", "*.mat")), key=os.path.getsize, reverse=True)
        if sys.argv[1:]:
            files = [f for f in files if os.path.basename(f)[:-4] in sys.argv[1:]]
        elif len(files) != 138:
            raise SystemExit("expected 138 problems, found %d" % len(files))
        tasks = [(f, t) for f in files for t in sorted(SOLVED)]
        solved, wrong, missed = collections.Counter(), [], collections.defaultdict(list)
        with multiprocessing.get_context("spawn").Pool(min(4, os.cpu_count() or 1)) as pool:
            for name, tol, claimed, ok, took in pool.imap_unordered(job, tasks):
                solved[tol] += ok
                if claimed and not ok:
                    wrong.append("%s at %g" % (name, tol))
                if not ok:
                    missed[tol].append(name)
    for tol in SOLVED:
        print("tolerance %g: %d of %d solved, published %d. Not solved: %s"
              % (tol, solved[tol], len(files), SOLVED[tol], ", ".join(sorted(missed[tol])) or "none"))
    print("wrong claims: %s" % (", ".join(sorted(wrong)) or "none"))
    if wrong or (not sys.argv[1:] and any(solved[t] < SOLVED[t] for t in SOLVED)):
        raise SystemExit("differs from the published result")


if __name__ == "__main__":
    main()
