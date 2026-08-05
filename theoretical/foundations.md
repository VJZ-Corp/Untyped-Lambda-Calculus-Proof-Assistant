# $\lambda$-Calculus Foundations

We investigate the potential of the Untyped $\lambda$-Calculus as a foundation.

## Propositional and Predicate Logic

Propositional logic can be modeled as a Boolean Algebra, usually the minimal such algebra. 

**Definition**. Let $\top = \lambda x y .\ x$, and $\bot = \lambda x y .\ y$. Then, let $\wedge = \lambda x y .\ x \ y \ \bot$, $\vee = \lambda x y .\ x \ \top \ y$, and $\neg = \lambda x .\ x\ \bot\ \top$. Let this structure be known as $\mathbb{B}_{\lambda}$.

**Theorem**. The structure $\mathbb{B}_{\lambda}$ forms a boolean algebra.

*Proof*. We aim to verify the axioms of a boolean algebra. It is readily checked that $\wedge, \vee, \neg$ form the correct truth tables. This can form an isomorphism between $\mathbb{B}_{\lambda}$ and $\mathcal{P}(\{*\}) \cong \mathbf{2}$. This is enough the verify that $\mathbb{B}_{\lambda}$ is a boolean algebra. $\Box$

Now, we aim to add the quantifiers $\forall$ and $\exists$. Before that, we need to establish what it means to have a predicate $\varphi$ over some domain of discourse $\mathbf{D} = \{x,y,z,\dots\}$. We model $\varphi$ as a function $\varphi : \mathbf{D} \rightarrow \mathbb{B}_{\lambda}$. The essence of $\lambda$-Calculus is functions, so this isn't too hard.

> Work in progress

The most general form of $\forall$ is $\forall x \in \mathbf{D}, \varphi(x)$. The $x \in \mathbf{D}$ part checks that make sure that the domain is correct. From here, we take inspiration from game semantics of logic to develop our own "function" semantics. Namely, $\forall$ is a *challenge* function. It asks for anything, checks those which are members of $\mathbf{D}$, and then gives back $\varphi$'s output on it.

However, we run into an issue. How should we define equality?

### Metalogical Discussion

> Work in progress

*Remark*. We are faced with an interesting metalogical discussion. Namely, we proved the ismorphism $\mathbb{B}_{\lambda} \cong \mathcal{P}(\{*\})$ within a metalogical system where we already established the notion of isomorphism, modus ponens, etc. Can we prove this from purely within the $\lambda$-system? We are not quite equipped to prove it within the system as we are dependent on certain tools that we have not defined yet, such as $\forall$. However, we can prove some certain sub-lemmas.

**Lemma**. $(a \wedge b) \wedge c = a \wedge (b \wedge c)$.

*Proof (Internal)*. To rewrite in lambda terms, we have $\wedge \ (\wedge \ a \ b) \ c \stackrel{?}{\equiv}_{\beta} \wedge \ a \ (\wedge \ b \ c)$. Let us move on the left hand side first. We have $(\lambda x y .\ x \ y \ \bot) \ ((\lambda x y .\ x \ y \ \bot) \ a \ b) \ c$. 

$$
(\lambda x y .\ x \ y \ \bot) \ ((\lambda x y .\ x \ y \ \bot) \ a \ b) \ c \equiv_{\beta} \\
(\lambda x y .\ x \ y \ \bot) \ (a \ b \ \bot) \ c \equiv_{\beta} \\
(a \ b \ \bot) \ c \ \bot.
$$

Now, we move to the right hand side.

$$
(\lambda x y .\ x \ y \ \bot) \ a \ ((\lambda x y .\ x \ y \ \bot) \ b \ c) \equiv_{\beta} \\
(\lambda x y .\ x \ y \ \bot) \ a \ (b \ c \ \bot) \equiv_{\beta} \\
a \ (b \ c \ \bot) \ \bot
$$

## Arithmetic 

We can use the *Church Numeral* encoding for basic arithmetic. To summarize, for $n \in \mathbb{N}$ we have

$$
n \cong \lambda f . \ \lambda x . \ f^{\circ n} \ x.
$$

We assign the right handside function to be the definition of $n$. Now, we can write $n \ f \ x = f^{\circ n} \ x$.

*Remark*. This might seem circular, and it is, but so is the definition of $\mathbb{N}$ in regular mathematics. In particular, both WFFs and the $\mathrm{succ}$ definition rely on $\mathbb{N}$ existing.