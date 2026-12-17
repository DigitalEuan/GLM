"""L2/DEPTH expansion (D6): one more exact digit via the radix fibre."""
def step_digit(R, d, B=10):
    q, Rn = divmod(B*R, d)
    return q, Rn   # beta_k : R_k -> R_{k+1}; ERC identity maintained by caller
