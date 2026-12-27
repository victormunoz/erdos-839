# From finite reciprocal maxima to one infinite sequence

Victor Munoz · 27 December 2026 · Partial result on [Erdős 839](https://www.erdosproblems.com/839)

Call a strictly increasing list of positive integers admissible if no term equals a sum of two or more consecutive earlier terms. Write $H_A(x)=\sum_{a\in A,\ a\le x}1/a$ and let $F(x)$ be the maximum of this sum over **finite** admissible lists in $[1,x]$, without prescribing the first term.

**Theorem.** For any prescribed sequence $x_m\to\infty$ there is one infinite admissible $A$ starting with 1 such that

$$\limsup_{m\to\infty} H_A(x_m)/F(x_m)\ge 1/10.$$

**Consequence.** The assertion that every infinite admissible list has $H_A(x)=o(\log x)$ is equivalent to $F(x)=o(\log x)$. Indeed, take cutoffs witnessing a positive limsup of $F(x)/\log x$ if there are any. The other direction follows by truncation. Even restricting the infinite assertion to lists starting with 1 suffices. More generally the same equivalence holds with any eventually positive gauge in place of $\log x$, using the same closed cutoff convention on both sides.

This removes the need to nest candidate finite counterexamples. It leaves open both the logarithmic assertion and the question whether $\limsup a_n/n=\infty$ always holds. A strict cutoff instead of a closed one changes harmonic sums by at most $1/x$.

## 1. Appending a finite band

Maintain an admissible prefix starting with 1, all of whose running sums, including zero, belong modulo 5 to $C=\{0,1,-1\}$. Suppose its total is at most $U/2$, where $100\le U\le Y$. Given any admissible list in $[U,Y]$ of reciprocal mass $M$, we can append terms at most $5Y+2$, preserving the invariant and adding mass at least

$$M/5-O(Y/U^2).$$

All implied constants here are absolute. Split the band into successive cells $[u,5u/4)$ starting at $U$, intersected with the band. Discard cells from the left until the first with more than $3Y/u$ terms. The loss is at most $\sum_u 3Y/u^2=O(Y/U^2)$ by geometric summation. If none remains, append nothing. Otherwise the remaining list $b_1,\ldots,b_n$ is a suffix, hence admissible. Put $h=\lceil 2Y/u\rceil$. The first $h+1$ entries lie in that first retained cell since $Y/u\ge1$.

Append a guard integer $g\in[3u,3u+5)$ bringing the running sum to zero modulo 5. Next append

$$c_i=5b_i+E_i-E_{i-1},\qquad E_0=\cdots=E_h=0,\qquad E_{h+j}=(-1)^{j-1}\quad(j\ge1).$$

The running residues are as required. The guard exceeds the old total and is below the first new entry. Successive transformed entries increase by at least $5-4=1$. To check admissibility consider the possible source blocks.

* A block inside the transformed list has correction $E_j-E_{i-1}$ of absolute value at most 2. Equality with a transformed term forces equality before transformation since the correction difference has magnitude at most 4. This contradicts admissibility for a block of length at least two.
* A block confined to the old list is too small to hit the guard or anything later. A block ending at the guard is at most $U/2+3u+5<5u$.
* A block containing the guard and at least one transformed entry has sum at least $8u$. This exceeds all targets through $c_{h+1}$, including the transition term, since these are at most $25u/4+1$. If it contains at least $h$ transformed entries their sum alone is at least $5uh\ge10Y$. Otherwise the ending prefix residue is zero, so the block sum lies in $-C=C$ modulo 5. Every remaining target has residue $2$ or $-2$, a contradiction.

Finally $1/c_i=1/(5b_i)+O(1/b_i^2)$ and the total correction is $O(1/U)$. This proves the estimate.

In particular $F(x)\to\infty$. Start with 1 and repeatedly append the integers of $[U,5U/4)$ by this procedure for sufficiently large successive $U$. Each reference interval is admissible by size, its mass tends to $\log(5/4)$, and each step therefore adds at least a fixed positive mass.

## 2. Choosing bands for a single cutoff

Fix $0<\epsilon\le1/2$, $r=2-\epsilon$, $R=r(2+\epsilon)$ and $T=\log R$. Choose $B$ large enough that the current total is at most $B/2$, $B\ge100$ and $B^\epsilon\ge100$. Take a finite maximizer at $x>B^r$. For a uniform shift $\theta$ in $[0,T)$ use bands

$$[U_j,U_j^r),\qquad \log\log U_j=\log\log B+\theta+jT,\qquad j=0,1,\ldots$$

restricted to numbers at most $x$. Each number in $[B^r,x]$ is covered with probability $p=\log r/T$. On the double logarithmic axis its possible band starts form an interval of length $\log r$ entirely above the starting boundary, translated against a uniform grid shift. Endpoints of measure zero do not affect the average. By linearity some shift captures at least $p(F(x)-1-r\log B)$ in reciprocal mass.

Use that shift and append the occupied bands in order. Each restriction is a contiguous sublist. Use $Y=\min(x,U_j^r)$ in Section 1. After an append the whole list consists of distinct integers at most $5U_j^r+2$, so its sum is at most $28U_j^{2r}\le U_{j+1}/2$ since $U_{j+1}=U_j^R$ and $U_j^{r\epsilon}\ge100$. Skipping bands preserves the inequality. The sum of the error bounds is absolute and uniform since

$$\sum_j U_j^{-\epsilon}\le\sum_{j\ge0}B^{-\epsilon R^j}\le 2 B^{-\epsilon}.$$

At cutoff $5x+2$ the resulting list thus has mass at least $p(F(x)-1-r\log B)/5-O(1)$. Returning to $x$ costs only $O(1)$ by comparison with the full harmonic sum on $(x,5x+2]$.

## 3. Iteration

Begin with 1. At step $s\ge2$ set $\epsilon=1/s$, choose $B$ as above and then choose a later prescribed cutoff with $F(x_m)\ge s^2(1+\log B)$ and $x_m>B^r$. This is possible by divergence. Apply Section 2 to its own maximizer. The resulting nested prefixes have unbounded mass and their union is admissible, since any violation would already occur at a finite stage. At these selected cutoffs the ratio is at least $p/5-o(1)$, tending in lower bound to $1/10$. No estimate on this ratio at unselected intermediate cutoffs is needed.

## Context and checks

* [Formal Conjectures, 839](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/839.lean) gives the two questions. [Erdős Problem a Day](https://erdosproblemaday.com/day/839-consecutive-sums-reciprocal-growth-both-directions-refereed) summarizes recent bounds.
* [DotCSV, Almost logarithmic reciprocal growth, Sections 5–6](https://erdosproblemaday.com/submission/7beev2) inspired the use of telescoping prefix corrections and separated stages, building on [Davis and Codex](https://itsdavis.com/solved-conjectures/results/erdos-consecutive-reciprocal-growth/reciprocal-growth/). Here the input within a band is arbitrary. A constant five-residue construction isolates the boundary, and averaging transfers a proportion of the finite optimum. No priority claim is made.
* OpenAI Codex (GPT-6) developed the argument and code at Victor Munoz's request. A separate Codex agent reviewed the argument adversarially. An earlier attempted inference at interior cutoffs was discarded. No human peer review or formal verification is claimed.
* Run **python check.py** with Python 3.10+ for exact finite tests of the splice. The proof is independent of computation.
