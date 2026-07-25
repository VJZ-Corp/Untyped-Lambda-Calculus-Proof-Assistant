# Untyped $\lambda$-Calculus Theorem Interpreter 

> [!WARNING] 
> Please keep this repository private until completed (estimated June 2027)

## Project Proposal (Tentative)

> Work In Progress: Project Proposal

### Abstract

The purpose of this project is to develop a logical foundation for mathematics based on the Untyped $\lambda$-Calculus with $\beta$-reduction serving as the fundamental operation. This method allows for mathematics to be studied from that of a computational perspective. Furthermore, a core aim for this project is to develop a basic interactive theorem prover that can effectively and efficently prove theorems using this new foundational system.

### Relevant Background

Often in theoretical computer science research, we study the logical foundations of computer science from that of a mathematical standpoint. One would first develop strictly mathematical theories and build on top the rest of theoretical computer science. However, it does not have to be this way. This project aims to ground mathematics in computer science.

In the 1930s, coming out of mathematic's foundational crisis, Alonzo Church proposed his famous $\lambda$-Calculus which is a Turing Complete system when thought of as computation. However, Church himself proposed the $\lambda$-Calculus as a foundation to mathematics rather than a computational model. Despite this, the Untyped $\lambda$-Calculus never caught on because of the dominance of other foundations. For pure mathematicians, $\mathrm{ZFC}$ set theory (or even just $\mathrm{PA}$) was sufficent for virtually all mathematics. For computer scientists, they opted to switch to *typed* $\lambda$-Calculi because they are not inconsistent when passed through the Curry-Howard Correspondence (whereas the Untyped $\lambda$-Calculus is due to Curry's Paradox). 

### Contributions / Deliverables

The Untyped $\lambda$-Calculus is not doomed, however. It still is apparently consistent if one does not interpret it by the Curry-Howard Correspondence, and in fact basic arithmetical theories already exist upon it. Our specific aim with this project is to implement more complicated theories on top of the $\lambda$-Calculus. We aim to express equality via $\beta$-equivalence ($\equiv_{\beta}$) and build up to the following:

1. A natural interpretaion of the set-theoretic $\omega$ and some ordinals that follow it (preferably up to $\varepsilon_{0}$). 
2. A way to interpret $\mathbf{Q}$ (Robinson Arithmetic) or even $\mathrm{PA}$.
3. Basic undergraduate mathematical concepts such as limits, derivatives, and integrals. 

Another point of interest is that modern computing technology did not exist at the time of the Untyped $\lambda$-Calculus. A potential selling point of using $\lambda$-Calculus now is that, since it is a computational process at heart, it can self-automate some of the proofs. Some complicated proofs might be trivial by virtue of $\beta$-reduction and the Church-Rosser Theorem. However, due to more advanced but necessary tools such as the $\Theta$ or $\gamma$ fixed-point combinators, it is not always possible to abuse Church-Rosser directly. Thus, more advanced ways of proving $\equiv_{\beta}$ must be supported. We aim to give a proof-assistant that is able to do the following:

1. Provide support to creating theorems, giving names to variables, and verifying proofs.
2. Apply $\beta$-reduction and $\alpha$-conversion according to the user's desires.
3. Apply advanced reduction techniques either by DFS, BFS, or targetted reduction strategies (supported by the Church-Rosser theorem).
4. Give a graphical interface for the user to see proofs (optional).
