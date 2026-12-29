# Mix Dirichlet Noise into Root Priors

During self-play, always following the network's strongest preference can leave promising alternatives unexplored. A Dirichlet sample distributes extra probability across root moves. The supplied sample makes the effect of exploration repeatable.

## Each source has its own scale

Imagine legal prior weights of $9$ and $1$, and noise weights of $1$ and $3$. The first action gets $0.9$ of the prior and $0.25$ of the noise. With a noise fraction of $0.2$, its mixed probability becomes $0.8(0.9)+0.2(0.25)=0.77$.

Multiplying all the noise weights by a thousand should give the same result. The noise fraction describes its influence after each source has become a legal probability distribution.

## Large weights can describe ordinary odds

Two equal weights of $10^{308}$ each represent a half, yet their sum exceeds the range of ordinary double precision. Scaling a whole distribution by the same positive factor preserves its ratios. Measuring each group of legal weights relative to its own largest member gives bounded terms and at least one unit weight.

The endpoints are useful checks. Zero noise leaves the normalized prior intact, while a fraction of one leaves just the normalized noise.

## Common mistakes to avoid

- **Drawing fresh noise.** The supplied sample already specifies the variation.
- **Including illegal mass.** Unavailable moves would change the legal odds.
- **Mixing raw weights.** The larger total would receive more influence than intended.
- **Sharing one scale.** A very large prior could make tiny noise weights disappear.