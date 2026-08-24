"""QHDOPT QuTiP-backend demo.

Runs Quantum Hamiltonian Descent (QHD) entirely on your laptop using the QuTiP
backend -- a local Schrodinger-equation simulator. No API key and no quantum
hardware are required (unlike the D-Wave / IonQ backends).

Run with:
    conda run -n qhdopt python demos/qutip_demo.py

What to look for in the output
------------------------------
QHDOPT reports two solutions (see qhdopt/response.py, class Response):
  * "coarse"  -- the raw result decoded from the simulated quantum evolution.
                 It lives on a discrete grid whose fineness is set by `resolution`.
  * "refined" -- the coarse points fed into a classical local solver
                 (here scipy's TNC) to polish them to continuous precision.
`response.minimum` / `response.minimizer` return the refined solution when it
exists, otherwise the coarse one.

Both example problems below default to the box [0, 1]^d for their variables.
"""

from qhdopt import QHD
from sympy import symbols, exp


def demo_quadratic_programming():
    """2D nonconvex quadratic program.

    Minimize  f(x) = 1/2 x^T Q x + b^T x  over [0, 1]^2, with an indefinite Q
    (Q is not positive semidefinite, so the problem is nonconvex). This is the
    same instance used in QHDOPT/tests/test_backend.py; its minimum is -0.75.
    """
    print("=" * 60)
    print("Demo 1: 2D nonconvex quadratic program (QHD.QP)")
    print("=" * 60)

    Q = [[-2, 1],
         [1, -1]]
    b = [3 / 4, -1 / 4]

    model = QHD.QP(Q, b)  # variables default to the unit box [0, 1]^2

    # QuTiP backend. resolution -> qubits per variable (grid fineness);
    # time_discretization -> number of steps in the simulated QHD evolution.
    # QuTiP requires the "onehot" embedding, which is the qutip_setup default.
    model.qutip_setup(
        resolution=6,
        time_discretization=40,
        post_processing_method="TNC",  # pure-scipy refinement (no Ipopt needed)
    )

    response = model.optimize(verbose=1)

    print(f"\nRefined minimizer: {response.minimizer}")
    print(f"Refined minimum:   {response.minimum:.6f}   (expected ~ -0.75)")
    print()
    return response


def demo_nonlinear_programming():
    """1D nonconvex nonlinear program via the SymPy entry point.

    Minimize  f(x) = exp(3x) * (x - 0.6)^2  over [0, 1]. The exp factor makes
    the landscape asymmetric/nonconvex while keeping a single well near x~0.5
    that QHD should locate.
    """
    print("=" * 60)
    print("Demo 2: 1D nonconvex problem (QHD.SymPy)")
    print("=" * 60)

    x = symbols("x")
    f = exp(3 * x) * (x - 0.6) ** 2

    model = QHD.SymPy(f, [x], bounds=(0, 1))
    model.qutip_setup(
        resolution=8,
        time_discretization=40,
        post_processing_method="TNC",
    )

    response = model.optimize(verbose=1)

    print(f"\nRefined minimizer: x = {response.minimizer}")
    print(f"Refined minimum:   f  = {response.minimum:.6f}")
    print()
    return response


if __name__ == "__main__":
    demo_quadratic_programming()
    demo_nonlinear_programming()
    print("Done. Both problems solved locally with the QuTiP backend.")
