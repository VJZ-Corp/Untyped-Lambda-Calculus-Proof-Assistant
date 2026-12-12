# $\lambda$-Calculus Foundations Proof of Concept

We investigate the potential of the Untyped $\lambda$-Calculus as a foundation.

## Propositional and Predicate Logic

Propositional logic can be modeled as a Boolean Algebra, usually the minimal such algebra. 

**Definition**. Let $\top = \lambda x y .\ x$, and $\bot = \lambda x y .\ y$. Then, let $\wedge = \lambda x y .\ x \ y \ \bot$, $\vee = \lambda x y .\ x \ \top \ y$, and $\neg = \lambda x .\ x\ \bot\ \top$. Let this structure be known as $\mathbb{B}_{\lambda}$.

**Theorem**. The structure $\mathbb{B}_{\lambda}$ forms a boolean algebra.

*Proof*. We aim to verify the axioms of a boolean algebra. It is readily checked that $\wedge, \vee, \neg$ form the correct truth tables. This can form an isomorphism between $\mathbb{B}_{\lambda}$ and $\mathcal{P}(\{*\}) \cong \mathbf{2}$. This is enough the verify that $\mathbb{B}_{\lambda}$ is a boolean algebra. $\Box$

