# Two necessary reorderings in graceful leaf deletion

**Xuchen Zhang** · Research note · 22 December 2026  
AI-assisted mathematical work. Unrefereed. See the [disclosure and reproduction instructions](README.md).

## 1. The question and the answer

A tree with $n$ edges is **graceful in an order** of its vertices if, numbering them $0,\ldots,n$ in that order, the absolute differences on its edges are exactly $1,\ldots,n$. Start with three paths meeting only at a common endpoint $x$. Each path has at least two edges. Keep this entire named tree permanently. Extend its three tips outwards by paths of $A,B,C$ additional vertices, respectively.

At each step remove one actual auxiliary leaf and give the remaining tree a graceful order. The initial order must also be graceful. A step costs zero if the survivors keep their relative order and one otherwise. A single paid step can permute **all** survivors. The two endpoint orders and the interleaving of the deletions are free choices. Every auxiliary vertex must eventually be removed.

**Theorem.** The minimum total cost is exactly two whenever

$$
 C\ge40,\qquad B\ge1860+18C,\qquad A\ge3612+4(B+C+1).
$$

The thresholds are sufficient. We make no optimality claim for these constants. The problem concerns compatible orders through time. A static graceful labeling of each individual tree alone gives no such compatibility. No claim on general graceful trees or on priority is made here.

**Upper bound.** Choose one arm. The other two together are a path. Use the classical zero-rotatability theorem for paths [1] to give $x$ label zero on this path. Grow the entire chosen arm from $x$, each time inserting the new tip at the extreme opposite its parent. This keeps all old differences and realizes the new maximum. Undo these extensions as far as the permanent tip. This deletes just the chosen auxiliary tail for free. Prepare such orders for the three successive batches. On the final deletion of each of the first two batches we may put the survivors in the starting order of the next batch. This costs at most two in total.

We prove the lower bound in reverse time. A **free stage** is a sequence of births in which each new leaf is inserted into the current order, changing no old relative order. Write $e_z$ for the edge joining a new vertex $z$ to its parent on its arm. Comparisons of edges refer to their absolute differences. Two consecutive births **on an arm** may be separated by births on other arms. A run, by contrast, refers to consecutive steps of the entire sequence.

## 2. Gaps in a fixed earlier order

We recall the suffix criterion and the projection of regular cuts from Younso [3, p. 4]. At one insertion the old differences increase by zero or one, preserving strict order since ties are forbidden. In the old spectrum $1,\ldots,n$, those that increase therefore form a final interval. They are precisely the edges crossing the new point, and precisely those now longer than the new edge. These comparisons persist.

Fix an earlier order $K$ with $n$ edges. A later birth $z$ projects to the gap $g_z$ equal to the number of vertices of $K$ to its left. For a gap $g$, let $D_g$ count the edges of $K$ not crossing it. Write $D_z$ for $D_{g_z}$ when indexing by vertices. Call a gap usable if the edges crossing it have differences $D_g+1,\ldots,n$ in $K$. All projected gaps are usable by the preceding paragraph, and $D_z$ counts exactly the edges of $K$ shorter than $e_z$. In particular $e_u>e_v$ implies $D_u\ge D_v$ for births after $K$.

For usable **interior** gaps we will use three facts.

1. Equal counts imply identical gaps. Equal crossing sets determine the same cut in a connected graph, up to complement, and the first vertex is on the left in both cuts.
2. There is no strict peak. For $f<g<h$ we cannot have $D_f,D_h<D_g$. The edge of difference $D_g$ would cross both outer gaps and miss the middle one.
3. $\max(D_g,D_h)\ge |g-h|$. The edge of difference $\max(D_g,D_h)+1$ crosses both gaps and thus has length at least $|g-h|+1$.

An exterior insertion must use the opposite extreme as its parent. Once an arm makes an interior insertion it can only make interior insertions thereafter. If $v$ follows $u$ on one arm, call it a **fold** if it lies between $u$ and the parent of $u$. This is equivalent to $e_v<e_u$.

Here is the counting identity used throughout. Take $K$ immediately before $u$, reflect the order so $u<v$, and put $g=g_u$, $h=g_v$, $k=h-g$. Let $B'$ be the births strictly between their birth times. Then

$$
 D_h=k-[e_u<e_v]+\sum_{b\in B'}\big([u<b<v]-[e_b<e_v]\big). \tag{1}
$$

Brackets are indicators. The number of points strictly between $u,v$ at the birth of $v$ is the number of earlier edges shorter than $e_v$. Subtracting the shorter edges born after $K$ gives (1). A positive summand requires $u<b<v<p$, where $p$ is the parent of $b$.

## 3. When only two arms move

The following argument works for two growing tips on any fixed base tree. A tip is **eligible** if it is an extreme or one of the two vertices immediately beside an all-crossing gap (an inner vertex of an $\alpha$-labeling).

**Lemma 1.** In a free stage with only two arms moving, a tip whose arm grows at least three times before the stage's last step was eligible in the initial order. A run of three on one arm also forces eligibility immediately before the run, even if the stage ends there.

### An adjacent pair that cannot continue

Suppose the last two births $b,v$ are on different arms and in the current order $u<b<v<p$ with $b,v$ adjacent and respective edges $bp,uv$. Write their ranks as $s-1,s$. Earlier edges cross both newborns or neither, so $bp$ and $uv$ have consecutive differences $d+2,d+1$, in that order, with $d\ge1$. The gap $s$ is usable with count $d$.

No usable gap has lower count, since both edges would have to cross it and their only common gap is $s$. Inserting at $s$ from either leaf would give difference one, too short. Neither leaf is extreme. For an interior gap $h>s$, the count is at least $h-s$ by Section 2, so only $b$ can be the parent and equality is necessary (the new difference must be $D_h+1$). The old edge of difference $D_h+1$ crosses both gaps. Its ranks must be $s-1,h$, so it must be $bp$. Thus $D_h=d+1$ and the two crossing sets differ only by $uv$. Restricting to the tree before these two births would give equal crossing sets at distinct interior gaps, since $h-s=d+1\ge2$ and a previous vertex intervenes. This is impossible by connectedness. For $h<s$ the same distance argument forces an edge from rank $h-1$ to $s$, longer than the sole edge $uv$ at $v$. Neither arm can move.

### The first failure to fold

Consider only successors of interior births on the same arm. Let $v$ be the first such successor that fails to fold, with parent $u$. Any initial exterior births of the other arm between $u$ and $v$ can be moved before $u$. Indeed an exterior birth after an interior one can be made first, because its parent is already extreme. Then inserting the interior point in the same relative position gives the identical final order. Consequently we can take the intervening births to be interior. After the first they all fold, so their edge intervals are nested, and the open interval of each contains no earlier intervening birth.

Use (1) in this adjusted history. We have $D_g\le D_h$ and $D_h\ge k$. There must be a positive summand, hence $u<b<v<p$ with $e_b>e_v$. Its projection is between $g,h$ inclusive with count at least $D_h$. The no-peak and equal-count rules imply $g_b=h$.

We claim $b$ is the last intervening birth. Otherwise the next one $c$ satisfies $b<c<p$, $g_c\ge h$ and $D_c\le D_h$. If $g<h$, the no-peak rule forces $g_c=h$. Now $b,c$ had no old vertex, $u$, or earlier intervening birth between them at the birth of $c$, giving difference one despite $D_c=D_h\ge k>0$.

If $g=h$, two positive summands are impossible. All intervening births between two such helpers would have count $D_h$ by nesting, hence the same gap. The successor $c$ of the first helper $b$ would again have birth difference one. But $e_u$ does not cross $c$, since $e_u<e_b$ and $u<b<c$, so $e_u$ would be shorter still. Thus (1) gives $D_h=0$. Even a single helper followed by $c$ would now have $D_c=0$ and the same contradiction.

There is no point between $b$ and $v$ at the birth of $v$, by their common gap and nesting. The adjacent-pair argument ends the stage here. In particular before the last step every successor of an interior birth folds. With no intervening birth a failure to fold is impossible even on the last step, directly by (1).

### Two successive folds

Take the first three births $u,v,w$ of the chosen arm, all interior, in a prefix where all required folds hold. Move any initial exterior births of the other arm between these steps to before $u$ as above. Use $K$ immediately before $u$. Reflect so that

$$
 u<w<v<\operatorname{parent}(u).
$$

Write $g,h,l$ for the gaps of $u,v,w$. We have $g\le l\le h$ and $D_g\ge D_h\ge D_l$. The indicator subtracted outside the sum in (1) vanishes.

There are no negative summands. Indeed such a $b$ has $e_b<e_v<e_u$, so $e_u$ crosses $b$, and $b$ and its parent must both be to the right of $v$. Thus $e_b<e_w$ and $D_b\le D_l$. As $l\le h\le g_b$, the no-peak and equal-count rules force $l=h$. But then there is no vertex of $K$ between $w,v$. The births on the other arm from $b$ onwards up to $w$ stay to the right of $v$ by nesting. Any earlier intervening birth $q$ in $(w,v)$ would have its edge interval containing the later edge $e_b$, crossing $v$ but missing $w$. This gives $e_q>e_v>e_w>e_q$. Hence $w$ is born at distance one from $v$, impossible since $e_b<e_w$.

We now have $D_h\ge k$. If $l<h$, the edge of $K$ of difference $D_h$ crosses $l$ but neither $g$ nor $h$, trapping both endpoints in the $k$ ranks $g,\ldots,h-1$. This is impossible. Thus $l=h$.

Suppose $D_h>0$. At the birth of $w$, some intervening vertex $b$ in $(w,v)$ must have its edge crossing $w$. Indeed there are no vertices of $K$ in this interval, and counting its occupants minus the earlier non-$K$ edges shorter than $e_w$ gives $D_l>0$. Take the earliest intervening birth in this interval. Its edge must already cross $w$, by nesting. Write $p<w$ for its parent. Then $e_b<e_v$, whether $b$ was born before $v$ (its edge misses $v$) or after ($uv$ crosses $b$).

If $p<u$, then $b,v$ are adjacent when both first exist. No older intervening birth lies between them, and later intervening births until then are inside $(p,b)$. This gives $e_b\ge e_v$, impossible. Thus $u<p<w$.

At the birth of $b$ the interval $(p,b)$ contains no earlier intervening birth and neither $u$ nor $v$. If $p$ belongs to $K$, or if $p$ is a previous intervening birth with $g_p>g$, there are at most $k-1$ old vertices there, too few for $D_b=D_h\ge k$. The remaining possibility is $g_p=g$ for an intervening $p$. If $p$ was born before $v$, its own parent is to the right of $b$ by folding, and cannot be in $(b,v)$ by the choice of $b$ and $l=h$. Thus $p$ contributes positively to (1), so $D_h\ge k+1$, again too large for $(p,b)$. If $p$ was born after $v$, then $e_p<e_v$ and $D_g\le D_h$, forcing $g=h$. This gives birth difference one for $b$, again impossible.

Consequently $D_h=k=0$, all three gaps agree, and the parent of $u$ was immediately beside the all-crossing gap of $K$ because $u$ had birth difference one. Restriction to the starting order preserves this adjacency to the cut and the crossing of every retained edge. An exterior first birth would instead require its parent to be extreme. This proves Lemma 1, including the isolated run case.

## 4. Consequences of eligibility

The two extremes are adjacent in the tree by the maximum difference. At an all-crossing gap the two inner vertices are adjacent by difference one. The cut is unique by connectedness. Peeling an extreme leaf leaves its parent extreme on the opposite side and preserves gracefulness. Peeling an inner leaf removes difference one and reduces every other difference by one, leaving its parent inner on the other side. These are order restrictions.

Two tips of a tripod with every arm of length at least two cannot both be eligible. Only a mixed pair needs discussion. Peel the entire extreme arm and then the entire inner arm by the rules above. The cut persists on retained edges. In the remaining path $x$ is both extreme and inner, so its side of the cut consists just of $x$. Every edge would have to meet $x$, although this path starts at $x$ and has length at least two. Hence, by Lemma 1, in a free interval using only two arms, **one grows at most twice if we omit the last birth**, and at most three times overall.

On a path with $x$ labeled zero, at least two edges from either end, neither tip can be eligible. An extreme tip would have to be adjacent to $x$. If a tip is inner, reverse each side of the all-crossing cut separately. With $N$ vertices each difference $d$ becomes $N-d$. The tip becomes extreme and $x$ becomes inner. But an extreme tip forces the alternating path order, by peeling from that tip. The two inner vertices are then the other end and its neighbor, neither of which is $x$. By Lemma 1 a free path history keeping $x$ at zero has at most three births at each end.

**Lemma 2.** If a tip of arm $P$ is eligible at any time of a free stage, then each other arm has grown at most three times up to that time.

To see this, restrict each earlier order to the path consisting of the other two arms. First compare an earlier order $S$ with the eligible order. In the latter, peel $P$ down from its length $L$ to its length $l$ in $S$. Now restrict away the other vertices absent from $S$. The resulting order is precisely $S$ and its $P$ tip still has the corresponding extreme or inner position. We use the known gracefulness of $S$ here. Peeling the remaining $l$ vertices of $P$ from $S$ gives a graceful path with $x$ on the side determined by $L-l+l=L$ flips, independently of $S$. In the inner case reverse each side separately throughout, using restrictions of the same cut. These reversals commute with restriction. Complement all orders if needed. The projected history, skipping births on $P$, is free with $x$ always zero. The path bound proves the lemma.

In particular, once an arm has grown four times neither other arm can have a run of three, by Lemmas 1 and 2. Also, for any free stage with birth counts $a,b,c$,

$$
 \min(a,b)\le 8c+11. \tag{2}
$$

Indeed if both reach four, consider the one that does so second. It has at most three births up to the time the first reaches four. Split the remaining word at births on the third arm. In each of at most $c+1$ two-arm pieces the arm under consideration either has at most three births or is split by at most three births of the other into at most four runs of length at most two.

## 5. A short interval of interior births

Consider at most $T$ interior births on three arms after a fixed order $K$. Call a birth **high** if $D_z>T$ relative to $K$. Consecutive births on the same arm cannot be in the same gap if either is high. Otherwise the new parent-child distance at the child's birth is at most $T$, forcing both counts below $T$.

**Lemma 3.** Among three consecutive births $u,v,w$ on one arm, all three high, the last two cannot both fold.

If they did, reflect to have $u<w<v<\operatorname{parent}(u)$. Their gaps in $K$ are distinct. Consecutive ones are distinct by height, and equality of the first and third would force equality of all counts by monotonicity. Set $J$ to the actual order just before $u$, and use $j_z,d_z$ to denote gaps and counts relative to $J$. Distinct gaps stay distinct, giving

$$
 j_u<j_w<j_v,\qquad d_u>d_v>d_w .
$$

Apply (1) in $J$. A negative summand would again require $b$ and its parent both to the right of $v$, hence $e_b<e_w$. Thus $d_b\le d_w<d_v$ and $j_b>j_v$, producing a forbidden peak at $j_v$ between $j_w,j_b$. So $d_v\ge j_v-j_u$. The edge of $J$ of difference $d_v$ crosses $j_w$ but neither $j_u$ nor $j_v$. It must fit into $j_v-j_u$ ranks, which is impossible.

**Lemma 4.** Let $u,v$ be successive births on one arm, with $v$ high and failing to fold. At $v$ two current tips occupy the same gap of $K$, of count $H=D_v$. Every later birth in the interval has count at least $H$. If there is no run of three after $v$, at most four births follow it.

Reflect to have $u<v$. Then $g_u<g_v$ and $D_u<D_v$. In $J$ just before $u$ we likewise have $j_u<j_v$ and $d_u<d_v$. Equation (1) in $J$, with $d_v\ge j_v-j_u$, requires an intervening $b$ with $u<b<v<\operatorname{parent}(b)$. In $K$, $D_b\ge D_v$ and $g_u\le g_b\le g_v$. By the no-peak and equal-count rules, $g_b=g_v$. If any later birth had count below $D_v$, both $e_b$ and $e_v$ would have to cross it. Their open intervals intersect only in $(b,v)$, forcing the same gap and count instead. This proves the lower bound on all later counts without assuming $b$ is still a tip.

If $b$ already had a successor $c$ before $v$, its gap would differ from $g_b$. A fold would have $g_c>g_b$ and $D_c<D_b$, a forbidden peak between $g_u$ and $g_c$. A failure to fold would imply $D_c>D_b$. Applying the just-proved lower bound to $b,c$ would forbid the later $v$. Hence both $b$ and $v$ are current tips.

Until one of these two arms moves, at most two steps are possible on the third. The first step from either of the two tips must increase the count to $H'>H$ and hence fail to fold. By the result above it requires a current tip of count $H'$ on the third arm. Now two tips have count $H'$ and one has count $H$. Subsequent counts cannot fall below $H'$. Any increase above $H'$ requires another tip at that higher count, impossible. Equality is possible only from the remaining tip of count $H$, and at most once. This gives at most $2+1+1=4$ further births as claimed.

## 6. One dominant arm

**Lemma 5.** In a free stage, if $a\ge1805+2(b+c+1)$ then $b,c\le19$.

Take the start of the last three consecutive births on arm A, which must exist by the count. Following those three there are at most $2(b+c+1)$ births on A. Thus A has already grown at least $1802$ times before the triple and has length at least $1804$. Its tip there is eligible by Lemma 1. Each other arm has grown at most three times by Lemma 2 and can have no subsequent run of three.

If A's tip is inner at the start of the triple, all three tips are nonextreme (a leaf cannot be both inner and extreme here), so all further insertions are interior. Use the order just before the triple as $K$. If A's tip is extreme, it stays extreme until A makes an interior insertion. If this never happens Lemma 2 finishes the proof. Otherwise move $K$ forward to immediately before that insertion. The two other tips are still nonextreme and their counts of births so far are still at most three by Lemma 2. From $K$ onwards all insertions are interior in either case. The first is on A and the only possible run of three starts at the first step. Write $L\ge1804$ for the length of A in $K$.

Suppose there are at least $T=26$ steps left. Look at the first $T$. For a birth $z$ let $q$ be the number of vertices of $K$ between it and its parent. Counting shorter edges gives $q\le D_z+T-1$. If its parent $u$ is a birth in the interval then $q=|g_z-g_u|$. Moving a gap over $q$ vertices changes the count by at most their degree sum, at most $2q+1$ since only $x$ has degree three. Thus

$$
 D_u\le 3D_z+2T-1.
$$

* If the tip of A in $K$ is extreme, reflect it to rank zero. For the first birth on A the $q+1$ old vertices on the left include a leaf and have total degree at most $2(q+1)$. Hence $L-D_1\le2(q+1)$ and $D_1\ge(L-2T)/3$. Here the subscript 1 denotes the first birth on the selected arm. The third A occurs by step 21. Indeed each intervening segment on B and C has length at most nine. Omitting its last step leaves at most two births on one arm by Section 4, separating at most three runs of at most two on the other.
* If the tip of A is inner at gap $s$, by step 16 either B or C has occurred three times. Otherwise at most four births split A into at most five runs of lengths at most $3,2,2,2,2$, giving at most 15 steps. Select this other arm. Peeling A would remove alternating inner vertices, so its $L$ vertices include at least $\lfloor L/2\rfloor$ between the selected tip and the cut. The first birth on the selected arm has $|g_1-s|\le D_1$ by Section 2 since $D_s=0$. Thus $\lfloor L/2\rfloor\le q+D_1\le2D_1+T-1$.

In either case $D_1\ge(L-2T+1)/4$. Iterating the parent bound twice gives $D_3\ge(L-34T+17)/36>T$ because $L>70T-17=1803$. All three births are high. Lemma 3 forces a high failure to fold by step 21, and Lemma 4 permits only four more steps. This excludes step 26.

After the first step on A, at most 24 remain. Each other arm appears at most twice per consecutive group of three, so at most 16 more times. Including the at most three preceding $K$ yields the claimed 19.

## 7. Splitting at a paid birth

Suppose there is at most one paid birth. Exclude it and take the two free stages on either side, allowing an empty stage when no birth is paid. One stage contains at least $(A-1)/2\ge1805+2(B+C+1)$ births on A. By Lemma 5 it has at most 19 each on B and C. The other stage has

$$
 b\ge B-20\ge1840+18C,\qquad C\ge c\ge C-20\ge20 .
$$

Equation (2) gives $a\le8C+11$ in this other stage since $b>8C+11$. But $1840+18C>1805+2((8C+11)+C+1)$. Applying Lemma 5 with B dominant yields $c\le19$, a contradiction. This proves the lower bound and completes the theorem.

## References and scope

1. A. Rosa, *Labelling snakes*, Ars Combinatoria 3 (1977), 67–74, as cited by M. C. Superdock, [The Graceful Tree Conjecture, Theorem 2.3 and reference 47](https://arxiv.org/pdf/1403.1564v1#page=11). This is the only path existence result needed in Section 1.
2. R. Cattell, [Graceful labellings of paths](https://doi.org/10.1016/j.disc.2007.03.046), *Discrete Mathematics* 307 (2007), 3161–3176. This treats the broader static question of prescribing a vertex label.

3. A. Younso, [Graceful trees from prescribed path extensions](https://hexagonmath.org/pdf/2612.01478v1#page=4), p. 4. In addition to the regular-cut argument in Section 2, this paper reports a ten-vertex example in which no initial order permits a prescribed two-edge arm to be inserted one vertex at a time for free. Here we rule out even one paid step for an infinite family with a choice of schedule on three arms.
4. A. Younso, [A ranked-degree obstruction to graceful leaf insertion](https://hexagonmath.org/pdf/2612.01473v1#page=2), Theorem 2. The initial order there is fixed. Two transpositions at a single insertion count as just one paid step in our model.
5. Svyable/500, [Coordinated leaf extension when every rank insertion fails](https://github.com/Svyable/500/tree/3a5daa2cc84876aead469691a892f5f694d95c31/novel/477-stitch). The single-leaf problem there counts old vertices with changed ranks after compression. We count the steps at which any survivor order changes.

The lower bound is a paper argument. The accompanying code checks an explicit upper-bound history and finite local tests. Neither computation certifies the universal quantifiers in the proof.
