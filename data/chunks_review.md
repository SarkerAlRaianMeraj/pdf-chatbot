# Knowledge base review

274 chunks. Page = PDF page (1-48). Tick each box once you have compared it with the PDF.
Images of every table and figure are in `data/figures/`.

## 1. Tables (15)

### [ ] Table 1.2.1  ·  `tbl_1.2.1`
PDF page 6 · table (table) · 1.2 Data, Features and Targets

![Table 1.2.1](../data/figures/table_1.2.1.png)

| House | Area (m²) | Bedrooms | Age (years) | Distance to centre (km) | Price ($1000) |
|---|---|---|---|---|---|
| 1 | 82 | 2 | 15 | 6.5 | 210 |
| 2 | 120 | 3 | 4 | 9.0 | 345 |
| 3 | 65 | 1 | 32 | 2.1 | 190 |
| 4 | 150 | 4 | 10 | 14.2 | 360 |
| 5 | 98 | 3 | 22 | 4.8 | 268 |

### [ ] Table 1.3.1  ·  `tbl_1.3.1`
PDF page 7 · table (table) · 1.3 Types of Learning

![Table 1.3.1](../data/figures/table_1.3.1.png)

| Paradigm | Training signal | Typical goal | Example algorithms |
|---|---|---|---|
| Supervised | Inputs with correct labels | Predict labels for new cases | Linear and logistic regression, trees, SVM, neural networks |
| Unsupervised | Inputs only | Discover hidden structure | k-means, Gaussian mixtures, PCA |
| Reinforcement | Rewards from actions | Maximise long-term reward | Q-learning, policy-gradient methods |
| Self-supervised | Labels derived from the data itself | Learn reusable representations | Masked-word prediction, contrastive learning |

### [ ] Table 2.3.1  ·  `tbl_2.3.1`
PDF page 13 · table (table) · 2.3 Optimisation

![Table 2.3.1](../data/figures/table_2.3.1.png)

| Method | Cost per step | Stability | Typical use |
|---|---|---|---|
| Batch gradient descent | whole dataset | very smooth | small, convex problems |
| Stochastic (SGD) | one example | noisy | streaming or very large data |
| Mini-batch SGD | small batch | balanced | standard for neural networks |
| SGD with momentum | small batch | smoother | deep networks, long valleys |
| Adam | small batch | robust default | most deep-learning applications |

### [ ] Table 3.5.1  ·  `tbl_3.5.1`
PDF page 18 · table (table) · 3.5 Regularisation

![Table 3.5.1](../data/figures/table_3.5.1.png)

|  | Ordinary least squares | Ridge | Lasso |
|---|---|---|---|
| Penalty on weights | none | sum of squares | sum of absolute values |
| Direct formula available | yes | yes | no |
| Sets weights exactly to zero | no | no | yes |
| Handles correlated features | poorly | well | keeps one, drops others |
| Main benefit | simplicity | stability | feature selection |

### [ ] Table 4.4.1  ·  `tbl_4.4.1`
PDF page 22 · table (table) · 4.4 Generative and Discriminative Approaches · fixed by hand

![Table 4.4.1](../data/figures/table_4.4.1.png)

|  | Generative | Discriminative |
|---|---|---|
| What it learns | how each class produces data | where the class boundary lies |
| Examples | Naïve Bayes, discriminant analysis | logistic regression, SVM, neural nets |
| With little data | often better | may overfit |
| With lots of data | limited by its assumptions | usually more accurate |
| Can create new examples | yes | no |
| Missing feature values | handled naturally | need filling in first |

### [ ] Table 5.3.1  ·  `tbl_5.3.1`
PDF page 25 · table (table) · 5.3 Measuring Classification Performance · fixed by hand

![Table 5.3.1](../data/figures/table_5.3.1.png)

| Actual \ Predicted | Predicted Positive | Predicted Negative |
|---|---|---|
| Actual Positive | True positive (TP) | False negative (FN) |
| Actual Negative | False positive (FP) | True negative (TN) |

### [ ] Table 5.3.2  ·  `tbl_5.3.2`
PDF page 26 · table (table) · 5.3 Measuring Classification Performance

![Table 5.3.2](../data/figures/table_5.3.2.png)

| Measure | Calculation | Question answered |
|---|---|---|
| Accuracy | (TP + TN) / all | What fraction is correct? |
| Precision | TP / (TP + FP) | How reliable are the alarms? |
| Recall | TP / (TP + FN) | How many positives were found? |
| Specificity | TN / (TN + FP) | How many negatives were cleared? |
| F1 score | harmonic mean of precision and recall | Balance of the two |

### [ ] Table 5.5.1  ·  `tbl_5.5.1`
PDF page 28 · table (table) · 5.5 Diagnosing Problems

![Table 5.5.1](../data/figures/table_5.5.1.png)

| Training error | Validation error | Diagnosis | Remedies |
|---|---|---|---|
| High | High | Underfitting (high bias) | richer features, more flexible model, less regularisation, longer training |
| Low | High | Overfitting (high variance) | more data, regularisation, simpler model, early stopping, augmentation |
| Low | Low and close | Good fit | confirm once on the test set |

### [ ] Table 6.1.1  ·  `tbl_6.1.1`
PDF page 30 · table (table) · 6.1 k-Nearest Neighbours

![Table 6.1.1](../data/figures/table_6.1.1.png)

| Distance | Idea | Typical use |
|---|---|---|
| Euclidean | straight-line distance | continuous measurements |
| Manhattan | sum of differences along each axis | grid-like data, robustness to outliers |
| Cosine | difference in direction only | documents, word and image embeddings |
| Hamming | number of positions that differ | binary codes, categorical data |

### [ ] Table 6.2.1  ·  `tbl_6.2.1`
PDF page 31 · table (table) · 6.2 Naïve Bayes

![Table 6.2.1](../data/figures/table_6.2.1.png)

|  | k-NN | Naïve Bayes |
|---|---|---|
| Training effort | none (stores data) | one pass of counting |
| Prediction effort | high (compares with all data) | very low |
| Main assumption | similar inputs, similar outputs | features independent within class |
| Needs feature scaling | yes | no |
| Many features | struggles | handles well |
| Typical strength | flexible boundaries | text classification |

### [ ] Table 7.2.1  ·  `tbl_7.2.1`
PDF page 35 · table (table) · 7.2 Ensemble Methods

![Table 7.2.1](../data/figures/table_7.2.1.png)

|  | Bagging / random forest | Gradient boosting |
|---|---|---|
| How learners are trained | independently, in parallel | one after another |
| Typical base learner | deep trees | shallow trees |
| Mainly reduces | variance | bias |
| Risk of overfitting | low | higher; needs early stopping |
| Key settings | number of trees, features per split | number of trees, depth, learning rate |

### [ ] Table 7.3.1  ·  `tbl_7.3.1`
PDF page 36 · table (table) · 7.3 Support Vector Machines · fixed by hand

![Table 7.3.1](../data/figures/table_7.3.1.png)

| Kernel | Effect | Settings to tune |
|---|---|---|
| Linear | straight boundaries in the original space | C only |
| Polynomial | boundaries built from feature interactions | degree, C |
| Radial basis function (RBF) | smooth, flexible, local boundaries | width (gamma), C |

### [ ] Table 8.2.1  ·  `tbl_8.2.1`
PDF page 40 · table (table) · 8.2 Activation Functions

![Table 8.2.1](../data/figures/table_8.2.1.png)

| Name | Output range | Typical role and notes |
|---|---|---|
| Sigmoid | 0 to 1 | output for binary classification; saturates |
| tanh | −1 to 1 | centred on zero; saturates; common in recurrent nets |
| ReLU | 0 upwards | default for hidden layers; fast and simple |
| Leaky ReLU | all values | small slope for negatives avoids “dead” units |
| Softmax | 0 to 1, sums to 1 | output layer for multiclass classification |

### [ ] Table 9.3.1  ·  `tbl_9.3.1`
PDF page 46 · table (table) · 9.3 Dimensionality Reduction

![Table 9.3.1](../data/figures/table_9.3.1.png)

| Method | Output | How it is fitted | Main choice |
|---|---|---|---|
| k-means | one cluster per example | assign–update rounds | number of clusters |
| Gaussian mixture | membership probabilities | expectation–maximisation | number and shape of components |
| DBSCAN | clusters of any shape, plus noise | density search | neighbourhood size |
| PCA | compact coordinates | eigendecomposition | number of components |
| Autoencoder | learned compact code | back-propagation | size of the bottleneck |

### [ ] Table A.1.1  ·  `tbl_A.1.1`
PDF page 47 · table (table) · A.1 Algorithm Selection Guide · fixed by hand

![Table A.1.1](../data/figures/table_A.1.1.png)

| Algorithm | Interpretability | Needs scaling | Scales to big data | Best suited for |
|---|---|---|---|---|
| Linear / logistic regression | high | yes | yes | baselines, explanation, many sparse features |
| k-nearest neighbours | medium | yes | slow | small, low-dimensional data |
| Naïve Bayes | medium | no | yes | text classification |
| Decision tree | high | no | yes | readable rules, mixed feature types |
| Random forest | medium | no | yes | robust default for tables |
| Gradient boosting | low | no | yes | highest accuracy on tables |
| Kernel SVM | low | yes | slow | medium-sized, high-dimensional data |
| Neural network | low | yes | yes | images, audio, text, very large data |

## 2. Figures (18)

### [ ] Figure 1.5.1  ·  `fig_1.5.1`
PDF page 8 · figure (figure) · 1.5 The Machine Learning Workflow · fixed by hand

![Figure 1.5.1](../data/figures/fig_1.5.1.png)

> Caption: The iterative machine learning workflow. The test set is used only once, after all tuning is complete.
> What the figure shows: Flowchart of the iterative machine learning workflow, eight rounded boxes joined by arrows. Top row, left to right: 'Define problem' -> 'Collect & clean data' -> 'Engineer features' -> 'Train model'. An arrow goes down from 'Train model' to 'Evaluate on validation set'. Bottom row, right to left: 'Evaluate on validation set' -> 'Tune hyperparameters' -> 'Final test set check' -> 'Deploy & monitor'. A curved arrow goes from 'Tune hyperparameters' back up to 'Train model' (the tuning loop). A dashed orange arrow labelled 'new data' goes from 'Deploy & monitor' back to 'Collect & clean data'. 'Deploy & monitor' is drawn in orange; the other boxes are blue. So the step right after 'Train model' is 'Evaluate on validation set', and the test set is checked only once, after tuning, just before deployment.

### [ ] Figure 2.2.1  ·  `fig_2.2.1`
PDF page 12 · figure (figure) · 2.2 Probability and Uncertainty · fixed by hand

![Figure 2.2.1](../data/figures/fig_2.2.1.png)

> Caption: Left: Gaussian curves with different means and spreads. Right: contours of a two-dimensional Gaussian with strongly correlated features.
> What the figure shows: Two panels. Left, titled 'Univariate Gaussian densities': three bell curves over x from -6 to 6, density axis 0 to 0.5. Legend: blue mu = 0, sigma = 1 (peak about 0.40 at x = 0); orange mu = 0, sigma = 2 (wider and flatter, peak about 0.20 at x = 0); green mu = 2, sigma = 0.7 (narrowest and tallest, peak about 0.57 at x = 2). Right, titled 'Bivariate Gaussian, rho = 0.7': filled contour plot of a two-dimensional Gaussian over x1 and x2 (both about -3 to 3), centred at (0, 0). The ellipses are stretched along the diagonal from bottom-left to top-right, showing strong positive correlation (rho = 0.7) between the two features.

### [ ] Figure 2.3.1  ·  `fig_2.3.1`
PDF page 13 · figure (figure) · 2.3 Optimisation · fixed by hand

![Figure 2.3.1](../data/figures/fig_2.3.1.png)

> Caption: Gradient descent on a long, narrow valley. A modest learning rate (left) converges smoothly to the minimum (star); a large one (right) zig-zags across the valley.
> What the figure shows: Two panels showing gradient descent on the same long, narrow valley (elliptical contour lines over weights w1 and w2, each from -3 to 3). The minimum is marked with a red star at (0, 0). Both runs start near (2.6, 2.4). Left, 'Learning rate eta = 0.1': the orange path moves in small, shrinking steps along a smooth curve and converges to the star. Right, 'Learning rate eta = 0.6': the path zig-zags across the valley (jumping to about (-2.1, 1.0), then (1.7, 0.4), then (-1.3, 0.15) and so on), bouncing from side to side before settling at the star. A modest learning rate converges smoothly; a large one zig-zags.

### [ ] Figure 3.2.1  ·  `fig_3.2.1`
PDF page 16 · figure (figure) · 3.2 Fitting by Least Squares · fixed by hand

![Figure 3.2.1](../data/figures/fig_3.2.1.png)

> Caption: A least-squares line fitted to 30 noisy observations. The dotted segments are residuals; the fitted line makes the sum of their squares as small as possible.
> What the figure shows: Scatter plot of 30 noisy observations (blue dots) with a fitted least-squares straight line (orange). x-axis 'Feature x' from 0 to 10; y-axis 'Target y' from about 3 to 26. Legend: 'Observations' and 'Fit: y-hat = 1.91x + 3.43' (slope 1.91, intercept 3.43). Dotted vertical segments join each point to the line; these are the residuals, and least squares makes the sum of their squares as small as possible.

### [ ] Figure 3.3.1  ·  `fig_3.3.1`
PDF page 17 · figure (figure) · 3.3 Flexibility, Underfitting and Overfitting · fixed by hand

![Figure 3.3.1](../data/figures/fig_3.3.1.png)

> Caption: Polynomial regression of increasing degree. The dashed curve is the true underlying pattern.
> What the figure shows: Three panels of polynomial regression on the same small set of points (blue dots, x from 0 to 1, y from about -1.2 to 1.4). The dashed grey curve in each panel is the true underlying pattern (one wave like a sine curve). Left, 'Degree 1 (underfit)': a straight falling line that misses the wave. Middle, 'Degree 3 (good fit)': a smooth curve that follows the dashed true pattern closely. Right, 'Degree 12 (overfit)': a wild curve that passes through the points but shoots up and down between them, especially near x = 0 and x = 1. Degree 1 underfits, degree 3 fits well, degree 12 overfits.

### [ ] Figure 3.4.1  ·  `fig_3.4.1`
PDF page 18 · figure (figure) · 3.4 The Bias–Variance Trade-off · fixed by hand

![Figure 3.4.1](../data/figures/fig_3.4.1.png)

> Caption: As complexity grows, bias falls and variance rises. Error on new data is lowest in between.
> What the figure shows: Line chart of error against model complexity (x-axis 'Model complexity ->', no numbers; y-axis 'Error' from 0 to 1.4). Four lines: blue 'Bias^2' falls from about 1.25 to about 0.05 as complexity grows; orange 'Variance' rises from about 0.03 to about 1.13; red 'Expected test error' is U-shaped, starting about 1.35, falling to a minimum of about 0.7 in the middle, and rising to about 1.26; grey dotted 'Irreducible noise' is flat at about 0.08. A vertical dashed line labelled 'sweet spot' marks the middle, where expected test error is lowest and bias^2 and variance cross (both about 0.3). As complexity grows bias falls and variance rises; error on new data is lowest in between.

### [ ] Figure 4.1.1  ·  `fig_4.1.1`
PDF page 21 · figure (figure) · 4.1 Logistic Regression · fixed by hand

![Figure 4.1.1](../data/figures/fig_4.1.1.png)

> Caption: Left: the sigmoid function. Right: probability of class 1 predicted by logistic regression on two groups of points; the black line is the decision boundary at probability one half.
> What the figure shows: Two panels. Left, 'Sigmoid sigma(z) = 1/(1 + e^(-z))': an S-shaped blue curve over z from about -8 to 8, rising from 0 to 1. A dotted horizontal line marks 0.5 and a dotted vertical line marks z = 0; the curve crosses 0.5 exactly at z = 0. Right, 'Logistic regression: P(y = 1 | x)': two groups of points over x1 and x2 (both about -4 to 4), blue points (class 0) lower-left and red points (class 1) upper-right. The background is shaded by predicted probability of class 1 (colour bar from 0.00 blue to 0.90+ red, with ticks 0.00, 0.15, 0.30, 0.45, 0.60, 0.75, 0.90). A straight black diagonal line running from upper-left to lower-right is the decision boundary, where the predicted probability is one half (0.5).

### [ ] Figure 5.2.1  ·  `fig_5.2.1`
PDF page 25 · figure (figure) · 5.2 Cross-Validation · fixed by hand

![Figure 5.2.1](../data/figures/fig_5.2.1.png)

> Caption: Five-fold cross-validation. Every example is used for validation exactly once.
> What the figure shows: Diagram of five-fold cross-validation. Five rows, 'Round 1' to 'Round 5', each a bar split into five equal folds. In each round one fold is orange (the 'validation fold') and the other four are grey-blue ('training fold'). The orange fold moves one place to the right each round: fold 1 in Round 1, fold 2 in Round 2, up to fold 5 in Round 5. Each round produces a score ('score 1' to 'score 5'). Text below: 'Cross-validation score = average of the five scores'. Every example is used for validation exactly once.

### [ ] Figure 5.3.1  ·  `fig_5.3.1`
PDF page 27 · figure (figure) · 5.3 Measuring Classification Performance · fixed by hand

![Figure 5.3.1](../data/figures/fig_5.3.1.png)

> Caption: ROC curves for two classifiers on the same test data.
> What the figure shows: ROC curves for two classifiers on the same test data. x-axis 'False positive rate' from 0 to 1; y-axis 'True positive rate' from 0 to 1. Legend: blue 'Logistic regression (AUC=0.86)'; orange 'k-NN (k=15) (AUC=0.95)'; grey dashed 'Random guess' (the diagonal from (0,0) to (1,1)). The orange k-NN curve bows furthest towards the top-left corner (true positive rate about 0.83 at false positive rate 0.07, about 0.92 at 0.14). The blue logistic curve is lower (about 0.73 at 0.13, 0.85 at 0.3). k-NN with k = 15 has the higher AUC, 0.95 against 0.86.

### [ ] Figure 5.5.1  ·  `fig_5.5.1`
PDF page 27 · figure (figure) · 5.5 Diagnosing Problems · fixed by hand

![Figure 5.5.1](../data/figures/fig_5.5.1.png)

> Caption: Training and validation loss during training. The widening gap after the dashed line signals overfitting.
> What the figure shows: Line chart of loss against training time. x-axis 'Epoch' from 0 to 100; y-axis 'Loss' from 0 to 1.2. Blue 'Training loss' starts at about 1.2 and keeps falling to about 0.05 at epoch 100. Orange 'Validation loss' starts at about 1.25, falls to a minimum of about 0.17 and then rises slightly to about 0.19 by epoch 100. A vertical dashed line labelled 'early stop' is at about epoch 76 (read from the picture; the book gives no exact number), where validation loss is lowest. After that line the gap between the two curves widens, which signals overfitting.

### [ ] Figure 6.1.1  ·  `fig_6.1.1`
PDF page 29 · figure (figure) · 6.1 k-Nearest Neighbours · fixed by hand

![Figure 6.1.1](../data/figures/fig_6.1.1.png)

> Caption: Decision regions of k-NN on two interleaved crescents. One neighbour overfits; seventy-five oversmooth.
> What the figure shows: Three panels of k-nearest-neighbour decision regions on the same two interleaved crescents (blue points and red points; no axis numbers). Panel titles: 'k = 1', 'k = 15', 'k = 75'. With k = 1 the boundary is very jagged, with small islands around single points (it overfits). With k = 15 the boundary follows the crescent shape smoothly. With k = 75 the boundary is nearly a straight diagonal line that cuts through the crescents (it oversmooths). One neighbour overfits; seventy-five oversmooth.

### [ ] Figure 7.1.1  ·  `fig_7.1.1`
PDF page 33 · figure (figure) · 7.1 Decision Trees · fixed by hand

![Figure 7.1.1](../data/figures/fig_7.1.1.png)

> Caption: A two-level decision tree for loan approval. Every path from the root to a leaf is a readable rule.
> What the figure shows: A two-level decision tree for loan approval. Root node: 'Income above 40k?'. If no -> node 'Has guarantor?': yes -> leaf 'Approve'; no -> leaf 'Reject'. If yes -> node 'Debt ratio above 0.45?': yes -> leaf 'Reject'; no -> leaf 'Approve'. The four rules: income not above 40k and has guarantor -> Approve; income not above 40k and no guarantor -> Reject; income above 40k and debt ratio above 0.45 -> Reject; income above 40k and debt ratio not above 0.45 -> Approve.

### [ ] Figure 7.1.2  ·  `fig_7.1.2`
PDF page 34 · figure (figure) · 7.1 Decision Trees · fixed by hand

![Figure 7.1.2](../data/figures/fig_7.1.2.png)

> Caption: Three impurity measures for a two-class group, as the proportion of one class varies.
> What the figure shows: Line chart of three impurity measures for a two-class group. x-axis 'Proportion of class 1, p' from 0 to 1; y-axis 'Impurity' from 0 to 1. Legend: blue 'Entropy (bits)'; orange 'Gini x2' (the Gini index doubled so it fits the same scale); green 'Misclassification'. All three are 0 at p = 0 and p = 1 (a pure group) and highest at p = 0.5 (an even mix). At p = 0.5 entropy is 1 bit, Gini x2 is 1 (so Gini itself is 0.5), and misclassification is 0.5. Entropy and Gini are smooth arches; misclassification is a straight-sided triangle.

### [ ] Figure 7.3.1  ·  `fig_7.3.1`
PDF page 36 · figure (figure) · 7.3 Support Vector Machines · fixed by hand

![Figure 7.3.1](../data/figures/fig_7.3.1.png)

> Caption: Left: a linear SVM with its margin (dashed) and support vectors (circled). Right: a kernel SVM drawing a curved boundary between two interleaved crescents.
> What the figure shows: Two panels. Left, 'Maximum-margin hyperplane': blue points lower-left and red points upper-right (x1 and x2 from -4 to 4). A solid black line separates them, with two parallel grey dashed lines on either side marking the margin. Three points sitting on the dashed margin lines are circled: these are the support vectors (one blue near (-0.9, -0.3) and two red near (0.3, 1.0) and (1.0, 0.05)). Right, 'RBF kernel boundary': two interleaved crescents, blue points on top and red points below (x1 from about -1.5 to 2.5, y from -1 to 1.5). A curved black boundary drawn by a kernel SVM with an RBF (radial basis function) kernel winds between the two crescents, with blue shading on one side and red on the other.

### [ ] Figure 8.1.1  ·  `fig_8.1.1`
PDF page 39 · figure (figure) · 8.1 From Neurons to Networks · fixed by hand

![Figure 8.1.1](../data/figures/fig_8.1.1.png)

> Caption: A fully connected network with three inputs, two hidden layers of four units, and two outputs. Every arrow carries its own learned weight—46 parameters in all, including biases.
> What the figure shows: Diagram of a fully connected neural network. Four columns of circles, labelled 'Input' (3 units), 'Hidden 1' (4 units), 'Hidden 2' (4 units) and 'Output' (2 units, drawn in orange). Every unit in one layer has an arrow to every unit in the next layer. Shape 3-4-4-2. Parameters: 3x4 + 4 = 16, 4x4 + 4 = 20, 4x2 + 2 = 10, so 46 parameters in all, including biases (as the caption says).

### [ ] Figure 8.2.1  ·  `fig_8.2.1`
PDF page 39 · figure (figure) · 8.2 Activation Functions · fixed by hand

![Figure 8.2.1](../data/figures/fig_8.2.1.png)

> Caption: Common activation functions.
> What the figure shows: Line chart of four common activation functions over z from -4 to 4 (y from about -1.5 to 3). Legend: blue 'Sigmoid' (S-curve from 0 to 1, equal to 0.5 at z = 0); orange 'tanh' (S-curve from -1 to 1, equal to 0 at z = 0); green 'ReLU' (0 for negative z, then a straight line equal to z for positive z); purple dashed 'Leaky ReLU' (same as ReLU for positive z, but a small negative slope for negative z, reaching about -0.4 at z = -4). Leaky ReLU is the one that keeps a small slope for negative inputs.

### [ ] Figure 9.1.1  ·  `fig_9.1.1`
PDF page 43 · figure (figure) · 9.1 Clustering · fixed by hand

![Figure 9.1.1](../data/figures/fig_9.1.1.png)

> Caption: k-means with three clusters. Crosses mark the centroids after 1, 2 and 10 rounds; starting from a poor position, they quickly migrate to the true groups.
> What the figure shows: Three panels showing k-means clustering with three clusters (k = 3) on the same points (no axis numbers). Points are coloured by their current cluster (grey, light green and teal) and black crosses mark the three centroids. Panel titles: 'After 1 iteration', 'After 2 iterations', 'After 10 iterations'. After 1 iteration the centroids are poorly placed (one is far in the lower-right corner, one sits between two groups). After 2 iterations they have moved much closer to the three groups. After 10 iterations each cross sits in the middle of one of the three true groups (top, lower-left, lower-right).

### [ ] Figure 9.3.1  ·  `fig_9.3.1`
PDF page 45 · figure (figure) · 9.3 Dimensionality Reduction · fixed by hand

![Figure 9.3.1](../data/figures/fig_9.3.1.png)

> Caption: Left: the two principal directions of correlated two-dimensional data. Right: explained variance for small images of handwritten digits; about 20 of the 64 components retain 90% of the variation.
> What the figure shows: Two panels. Left, 'Principal directions': a cloud of correlated two-dimensional points (x1 from about -4 to 6, x2 from about -3.5 to 4) stretched along the diagonal. Two arrows from the centre: a long red arrow 'PC1' along the diagonal (the direction of most variation) and a short orange arrow 'PC2' at right angles to it. Right, 'Scree plot (8x8 digit images)': x-axis 'Component' from 0 to 64, y-axis 'Explained variance ratio' from 0 to 1. Blue bars ('Individual') show each component's share, starting at about 0.15 for the first and shrinking quickly. An orange line ('Cumulative') rises steeply and crosses the dotted 0.9 line at about component 20, reaching about 1.0 by component 50. About 20 of the 64 components keep 90% of the variation.

## 3. Everything else, in page order

### [ ] Cover and book details  ·  `book_cover`
PDF page 1 · text (book_info) · Cover · fixed by hand

> Book title: Machine Learning Essentials: Theory, Algorithms, and Practice. A compact first course covering the mathematics, the core algorithms, and the working habits of modern machine learning. Niduslab Learning Series, First Edition, 2026. Added note (not printed in the book): No individual author is named anywhere in the book; the preface is signed "Niduslab, December 2026".

### [ ] txt_001  ·  `txt_001`
PDF page 2 · text (paragraph) · Preface

> Machine learning is the discipline of building programs whose behaviour is shaped by data rather than written out rule by rule. In little more than a decade it has moved from research laboratories into search engines, medical imaging, fraud detection, translation and almost every field that handles data at scale. As a result, many students, managers and practitioners now need a clear and precise understanding of the subject—what each method does, why it works, and when it is likely to fail.
> This book is written to provide that understanding with a minimum of mathematics. Every important idea is introduced through a carefully worded, numbered definition, so that the vocabulary of the field is stated exactly and can be looked up quickly. Each chapter then builds on these definitions with explanation, figures that show the geometry of the methods, tables that compare alternatives side by side, worked examples drawn from realistic situations, and boxed Key Ideas. A small number of essential formulas are included where they genuinely aid understanding; all other ideas are expressed in words.

### [ ] txt_002  ·  `txt_002`
PDF page 2 · text (paragraph) · Preface

> How to read this book. Chapter 1 introduces the vocabulary and the overall workflow. Chapter 2 covers the core ideas from data representation, probability and optimisation. Chapters 3–4 develop linear models for regression and classification, the foundation for much of what follows. Chapter 5 explains how to evaluate and compare models honestly. Chapters 6–8 cover the main families of supervised learners: nearest neighbours and Naïve Bayes; trees, ensembles and support vector machines; and neural networks. Chapter 9 turns to unsupervised learning. The appendix offers an algorithm selection guide, a project checklist and notes on responsible practice.
> Prerequisites. None beyond school-level arithmetic and curiosity. Readers who later want the full mathematical treatment will find suggestions in the appendix.
> Niduslab, December 2026

### [ ] Table of contents  ·  `book_contents`
PDF page 3, 4 · text (contents) · Contents · fixed by hand

> Chapter 1 What Is Machine Learning? (PDF page 5, printed page 1)
>   1.1 Defining Machine Learning (PDF page 5, printed page 1)
>   1.2 Data, Features and Targets (PDF page 5, printed page 1)
>   1.3 Types of Learning (PDF page 6, printed page 2)
>   1.4 Learning and Generalisation (PDF page 7, printed page 3)
>   1.5 The Machine Learning Workflow (PDF page 7, printed page 3)
>   1.6 Parameters and Hyperparameters (PDF page 8, printed page 4)
>   Chapter 1 Exercises (PDF page 9, printed page 5)
> Chapter 2 Foundations: Data, Probability and Optimisation (PDF page 10, printed page 6)
>   2.1 Representing Data (PDF page 10, printed page 6)
>   2.2 Probability and Uncertainty (PDF page 11, printed page 7)
>   2.3 Optimisation (PDF page 12, printed page 8)
>   Chapter 2 Exercises (PDF page 14, printed page 10)
> Chapter 3 Linear Models for Regression (PDF page 15, printed page 11)
>   3.1 The Linear Model (PDF page 15, printed page 11)
>   3.2 Fitting by Least Squares (PDF page 15, printed page 11)
>   3.3 Flexibility, Underfitting and Overfitting (PDF page 16, printed page 12)
>   3.4 The Bias–Variance Trade-off (PDF page 17, printed page 13)
>   3.5 Regularisation (PDF page 17, printed page 13)
>   3.6 Measuring Regression Quality (PDF page 18, printed page 14)
>   Chapter 3 Exercises (PDF page 19, printed page 15)
> Chapter 4 Linear Models for Classification (PDF page 20, printed page 16)
>   4.1 Logistic Regression (PDF page 20, printed page 16)
>   4.2 Training a Classifier (PDF page 21, printed page 17)
>   4.3 More Than Two Classes (PDF page 21, printed page 17)
>   4.4 Generative and Discriminative Approaches (PDF page 22, printed page 18)
>   Chapter 4 Exercises (PDF page 23, printed page 19)
> Chapter 5 Model Evaluation and Selection (PDF page 24, printed page 20)
>   5.1 Splitting the Data (PDF page 24, printed page 20)
>   5.2 Cross-Validation (PDF page 24, printed page 20)
>   5.3 Measuring Classification Performance (PDF page 25, printed page 21)
>   5.4 Choosing Hyperparameters (PDF page 26, printed page 22)
>   5.5 Diagnosing Problems (PDF page 27, printed page 23)
>   Chapter 5 Exercises (PDF page 28, printed page 24)
> Chapter 6 Nearest Neighbours and Naïve Bayes (PDF page 29, printed page 25)
>   6.1 k-Nearest Neighbours (PDF page 29, printed page 25)
>   6.2 Naïve Bayes (PDF page 30, printed page 26)
>   Chapter 6 Exercises (PDF page 32, printed page 28)
> Chapter 7 Trees, Ensembles and Support Vector Machines (PDF page 33, printed page 29)
>   7.1 Decision Trees (PDF page 33, printed page 29)
>   7.2 Ensemble Methods (PDF page 34, printed page 30)
>   7.3 Support Vector Machines (PDF page 35, printed page 31)
>   Chapter 7 Exercises (PDF page 37, printed page 33)
> Chapter 8 Neural Networks (PDF page 38, printed page 34)
>   8.1 From Neurons to Networks (PDF page 38, printed page 34)
>   8.2 Activation Functions (PDF page 39, printed page 35)
>   8.3 How Networks Learn (PDF page 40, printed page 36)
>   8.4 Training Networks Well (PDF page 40, printed page 36)
>   8.5 Specialised Architectures (PDF page 41, printed page 37)
>   Chapter 8 Exercises (PDF page 42, printed page 38)
> Chapter 9 Unsupervised Learning (PDF page 43, printed page 39)
>   9.1 Clustering (PDF page 43, printed page 39)
>   9.2 Gaussian Mixture Models (PDF page 44, printed page 40)
>   9.3 Dimensionality Reduction (PDF page 44, printed page 40)
>   Chapter 9 Exercises (PDF page 46, printed page 42)
> Appendix A Practical Guide and Further Reading (PDF page 47, printed page 43)
>   A.1 Algorithm Selection Guide (PDF page 47, printed page 43)
>   A.2 Project Checklist (PDF page 47, printed page 43)
>   A.3 Responsible Machine Learning (PDF page 48, printed page 44)
>   A.4 Further Reading (PDF page 48, printed page 44)

### [ ] txt_003  ·  `txt_003`
PDF page 5 · text (paragraph) · Chapter 1 What Is Machine Learning?

> Imagine being asked to write a program that decides whether an incoming e-mail is spam. A first attempt might list suspicious words and flag any message that contains them. The list soon grows unmanageable, spammers change their vocabulary, and genuine messages are caught by mistake. The alternative is to collect thousands of e-mails that people have already marked as spam or not spam, and let an algorithm discover for itself which patterns separate the two groups. That alternative is machine learning.

### [ ] Definition 1.1.1  ·  `def_1.1.1`
PDF page 5 · text (definition) · 1.1 Defining Machine Learning

> Definition 1.1.1 (Machine learning). Machine learning is the field of computer science concerned with algorithms that improve their performance on a task by learning from data, rather than by following decision rules written explicitly by a programmer. A system is said to learn when, for a clearly defined task and a clearly defined measure of success, its measured performance improves as it is given more relevant data.

### [ ] Model  ·  `term_model`
PDF page 5 · text (term) · 1.1 Defining Machine Learning

> Model. A model is the learned object that a machine learning algorithm produces: a function, rule set or structure that takes the description of a new case as input and returns a prediction, a score or a decision as output.

### [ ] Learning algorithm  ·  `term_learning_algorithm`
PDF page 5 · text (term) · 1.1 Defining Machine Learning

> Learning algorithm. A learning algorithm is the procedure that constructs a model from data. It specifies which family of models is considered, how the quality of a candidate model is measured, and how the best candidate is searched for.

### [ ] Dataset  ·  `term_dataset`
PDF page 5 · text (term) · 1.2 Data, Features and Targets

> Dataset. A dataset is an organised collection of records, called examples or instances, each describing one object or event of interest—one house, one patient, one transaction—in a consistent format.

### [ ] Feature  ·  `term_feature`
PDF page 5 · text (term) · 1.2 Data, Features and Targets

> Feature. A feature (also called an attribute, input variable or predictor) is a single measurable property recorded for every example, such as floor area, age or the number of times a word appears. The full set of features for one example forms its feature vector.

### [ ] Target  ·  `term_target`
PDF page 5 · text (term) · 1.2 Data, Features and Targets

> Target. The target (also called the label, output or response) is the quantity the model is asked to predict for each example, such as a house price or the word “spam”. Data in which every example carries a known target are called labelled data.

### [ ] txt_004  ·  `txt_004`
PDF page 5 · text (paragraph) · 1.2 Data, Features and Targets

> Data are usually arranged as a table in which each row is one example and each column is one feature, with the target in a final column. Table 1.2.1 shows a small dataset of this kind.

### [ ] Numerical and categorical features  ·  `term_numerical_and_categorical_features`
PDF page 6 · text (term) · 1.2 Data, Features and Targets

> Numerical and categorical features. A numerical feature takes values on a meaningful numeric scale on which differences and averages make sense, such as weight or temperature. A categorical feature takes one of a fixed set of named values with no natural arithmetic, such as colour or city. An ordinal feature is categorical but has a natural order, such as a satisfaction rating from “poor” to “excellent”.

### [ ] One-hot encoding  ·  `term_one_hot_encoding`
PDF page 6 · text (term) · 1.2 Data, Features and Targets

> One-hot encoding. One-hot encoding converts a categorical feature with several possible values into a group of yes/no columns, one per value, in which exactly one column is marked “yes” for each example. It allows algorithms that require numbers to use categorical information without implying a false ordering between categories.

### [ ] txt_005  ·  `txt_005`
PDF page 6 · text (paragraph) · 1.3 Types of Learning

> Learning problems are classified by the kind of feedback the algorithm receives during training.

### [ ] Definition 1.3.1  ·  `def_1.3.1`
PDF page 6 · text (definition) · 1.3 Types of Learning

> Definition 1.3.1 (Supervised learning). Supervised learning is learning from labelled data: the algorithm sees examples together with their correct targets and learns a mapping from features to targets that can be applied to new, unlabelled cases.

### [ ] Regression and classification  ·  `term_regression_and_classification`
PDF page 6 · text (term) · 1.3 Types of Learning

> Regression and classification. A supervised problem is a regression problem when the target is a continuous quantity, such as a price, a temperature or a waiting time. It is a classification problem when the target is one of a fixed set of categories, such as “spam / not spam” or the digit shown in an image. Classification with exactly two categories is called binary; with more than two, multiclass.

### [ ] Definition 1.3.2  ·  `def_1.3.2`
PDF page 6 · text (definition) · 1.3 Types of Learning

> Definition 1.3.2 (Unsupervised learning). Unsupervised learning is learning from data that carry no targets. The algorithm searches for structure on its own—groups of similar examples, simpler descriptions of the data, or unusual cases that do not fit the general pattern.

### [ ] Definition 1.3.3  ·  `def_1.3.3`
PDF page 6 · text (definition) · 1.3 Types of Learning

> Definition 1.3.3 (Reinforcement learning). Reinforcement learning is learning by interaction. An agent takes actions in an environment, receives numerical rewards or penalties as consequences, and gradually learns a strategy, called a policy, that maximises its total reward over time. It is never told the correct action directly.

### [ ] Self-supervised learning  ·  `term_self_supervised_learning`
PDF page 6, 7 · text (term) · 1.3 Types of Learning

> Self-supervised learning. Self-supervised learning creates training targets automatically from the structure of unlabelled data—for example, hiding a word in a sentence and asking the model to predict it—so that a model can learn useful general-purpose representations without human labelling.

### [ ] Training  ·  `term_training`
PDF page 7 · text (term) · 1.4 Learning and Generalisation

> Training. Training (or fitting) is the process of running a learning algorithm on data so that the model’s internal settings are adjusted to make its predictions agree as closely as possible with the known targets.

### [ ] Loss function  ·  `term_loss_function`
PDF page 7 · text (term) · 1.4 Learning and Generalisation

> Loss function. A loss function is a rule that assigns a non-negative penalty to each prediction according to how far it is from the true target. It is zero for a perfect prediction and grows as the prediction becomes worse. Training seeks the model with the smallest average loss.

### [ ] Hypothesis space  ·  `term_hypothesis_space`
PDF page 7 · text (term) · 1.4 Learning and Generalisation

> Hypothesis space. The hypothesis space is the complete set of candidate models a learning algorithm is allowed to choose from—for instance, all straight lines, or all decision trees up to a given depth. Its richness determines what patterns the algorithm is capable of representing.

### [ ] Definition 1.4.1  ·  `def_1.4.1`
PDF page 7 · text (definition) · 1.4 Learning and Generalisation

> Definition 1.4.1 (Generalisation). Generalisation is a model’s ability to perform well on new data drawn from the same source as the training data but not seen during training. The difference between a model’s performance on its training data and on new data is called the generalisation gap.

### [ ] txt_006  ·  `txt_006`
PDF page 7 · text (paragraph) · 1.4 Learning and Generalisation

> The central difficulty of the subject is that a model can always be made to fit its training data more closely—in the extreme, by simply memorising it—without becoming any better on new cases. Most of the ideas in this book are ways of managing that tension.

### [ ] Key Idea  ·  `key_1.4`
PDF page 7 · text (key_idea) · 1.4 Learning and Generalisation

> Key Idea: The goal of machine learning is not to fit the training data, but to generalise—to perform well on data the model has never seen. Every design choice should be judged by its effect on unseen data.

### [ ] Machine learning pipeline  ·  `term_machine_learning_pipeline`
PDF page 7, 8 · text (term) · 1.5 The Machine Learning Workflow

> Machine learning pipeline. A pipeline is the ordered sequence of steps that turns raw data into a working prediction system: collecting and cleaning data, transforming features, training a model, evaluating it, and deploying it. Every step that learns anything from data is part of the model and must be fitted on training data only. Real projects follow a fairly standard loop, shown in Figure 1.5.1. In practice, most of the effort goes into understanding the problem and preparing the data.

### [ ] Feature engineering  ·  `term_feature_engineering`
PDF page 8 · text (term) · 1.5 The Machine Learning Workflow

> Feature engineering. Feature engineering is the use of domain knowledge to create, transform or select features so that patterns relevant to the target become easier for a learning algorithm to detect—for example, converting a date of birth into an age, or a timestamp into “day of week”.

### [ ] Data drift  ·  `term_data_drift`
PDF page 8 · text (term) · 1.5 The Machine Learning Workflow

> Data drift. Data drift is a change, after deployment, in the characteristics of the data a model receives compared with the data it was trained on. Drift can silently degrade accuracy and is the main reason deployed models must be monitored and periodically retrained.

### [ ] Parameter  ·  `term_parameter`
PDF page 8 · text (term) · 1.6 Parameters and Hyperparameters

> Parameter. A parameter is an internal setting of a model whose value is learned automatically from the training data, such as the weights of a linear model or the split points of a decision tree.

### [ ] Definition 1.6.1  ·  `def_1.6.1`
PDF page 8 · text (definition) · 1.6 Parameters and Hyperparameters

> Definition 1.6.1 (Hyperparameter). A hyperparameter is a setting chosen by the practitioner before training begins that controls the learning process or the flexibility of the model—for example, the number of neighbours consulted, the depth of a tree or the strength of a penalty. Hyperparameters are chosen by comparing performance on held-out validation data, never on the final test data.

### [ ] Model capacity  ·  `term_model_capacity`
PDF page 8 · text (term) · 1.6 Parameters and Hyperparameters

> Model capacity. Capacity is the range and complexity of patterns a model is able to represent. A low-capacity model can express only simple relationships; a high-capacity model can express intricate ones but is more prone to memorising noise.

### [ ] Chapter Summary  ·  `sum_ch1`
PDF page 8 · text (summary) · Chapter 1 What Is Machine Learning?

> Chapter Summary
> • Machine learning builds predictive or descriptive models from data instead of hand-written rules.
> • Data are organised as examples described by features and, for supervised tasks, a target.
> • Supervised learning divides into regression (continuous targets) and classification (categories).
> • The real objective is good performance on unseen data, not on the training data.

### [ ] Exercises 1.1–1.4  ·  `exercises_ch1`
PDF page 9 · text (exercises) · Chapter 1 Exercises

> 1.1 For each problem, state whether it is regression, classification, clustering or reinforcement learning: forecasting tomorrow’s electricity demand; grouping customers by purchase history; recognising handwritten digits; teaching a drone to land.
> 1.2 Write the one-hot encoding of the colour sequence red, blue, blue, green.
> 1.3 Explain in your own words why a model with zero training error might still be a poor model.
> 1.4 Give one example of a parameter and one of a hyperparameter for a model you know.

### [ ] txt_007  ·  `txt_007`
PDF page 10 · text (paragraph) · Chapter 2 Foundations: Data, Probability and Optimisation

> Machine learning draws on three older disciplines. Linear algebra supplies the language for storing and transforming data; probability and statistics supply the tools for reasoning about noise and uncertainty; optimisation supplies the methods for finding the best model. This chapter introduces the ideas from each that the rest of the book relies on, explained in words and pictures rather than derivations.

### [ ] Vector  ·  `term_vector`
PDF page 10 · text (term) · 2.1 Representing Data

> Vector. A vector is an ordered list of numbers. In machine learning, a vector typically holds the feature values of one example; it can also be pictured as a point, or an arrow from the origin, in a space with one axis per feature.

### [ ] Matrix  ·  `term_matrix`
PDF page 10 · text (term) · 2.1 Representing Data

> Matrix. A matrix is a rectangular table of numbers arranged in rows and columns. A dataset is naturally stored as a matrix in which each row is one example and each column is one feature; this arrangement is called the data matrix or design matrix.

### [ ] Dimension  ·  `term_dimension`
PDF page 10 · text (term) · 2.1 Representing Data

> Dimension. The dimension of a dataset is the number of features used to describe each example. Data with hundreds or thousands of features are called high-dimensional.

### [ ] Distance and similarity  ·  `term_distance_and_similarity`
PDF page 10 · text (term) · 2.1 Representing Data

> Distance and similarity. A distance is a rule that assigns a non-negative number to every pair of examples, equal to zero only for identical examples and larger for examples that are less alike. The most common is the Euclidean distance, the straight-line distance between two points. A similarity measure works in the opposite direction, giving larger values to more alike examples.

### [ ] Dot product  ·  `term_dot_product`
PDF page 10 · text (term) · 2.1 Representing Data

> Dot product. The dot product of two vectors of equal length is obtained by multiplying their corresponding entries and adding the results. It is large and positive when the vectors point in similar directions, near zero when they are unrelated (perpendicular), and negative when they point in opposite directions. A linear model’s prediction is the dot product of a weight vector with a feature vector.

### [ ] Eigenvector and eigenvalue  ·  `term_eigenvector_and_eigenvalue`
PDF page 10 · text (term) · 2.1 Representing Data

> Eigenvector and eigenvalue. An eigenvector of a square matrix is a direction that the matrix only stretches or shrinks, without rotating. The stretching factor is the corresponding eigenvalue. For the covariance matrix of a dataset, the eigenvectors are the directions along which the data spread out, and the eigenvalues measure how much spread lies in each direction—the basis of principal component analysis (Chapter 9).

### [ ] Probability  ·  `term_probability`
PDF page 11 · text (term) · 2.2 Probability and Uncertainty

> Probability. A probability is a number between 0 and 1 that expresses how likely an event is: 0 means impossible, 1 means certain. In machine learning, probabilities express a model’s degree of confidence in its predictions.

### [ ] Random variable and distribution  ·  `term_random_variable_and_distribution`
PDF page 11 · text (term) · 2.2 Probability and Uncertainty

> Random variable and distribution. A random variable is a quantity whose value depends on chance, such as tomorrow’s temperature. Its probability distribution describes which values are possible and how likely each one is. Distributions over a countable set of values are discrete; those over a continuous range are continuous and are described by a density curve.

### [ ] Conditional probability  ·  `term_conditional_probability`
PDF page 11 · text (term) · 2.2 Probability and Uncertainty

> Conditional probability. A conditional probability is the probability of one event given that another is known to have occurred—for example, the probability that an e-mail is spam given that it contains the word “prize”. Most predictive models can be understood as estimating a conditional probability of the target given the features.

### [ ] Independence  ·  `term_independence`
PDF page 11 · text (term) · 2.2 Probability and Uncertainty

> Independence. Two events are independent if knowing that one has occurred does not change the probability of the other. They are conditionally independent given a third event if they become independent once that third event is known.

### [ ] Definition 2.2.1  ·  `def_2.2.1`
PDF page 11 · formula (definition) · 2.2 Probability and Uncertainty

> Definition 2.2.1 (Bayes’ theorem). Bayes’ theorem is the rule for updating a belief in light of new evidence. It states that the probability of a hypothesis after seeing evidence (the posterior) is proportional to the probability of the evidence under that hypothesis (the likelihood) multiplied by the probability of the hypothesis before seeing the evidence (the prior):
> P(hypothesis | evidence) = P(evidence | hypothesis) × P(hypothesis) / P(evidence)   (Equation 2.2.1)

### [ ] Worked Example: A medical test  ·  `ex_a_medical_test`
PDF page 11 · formula (worked_example) · 2.2 Probability and Uncertainty · fixed by hand

> Worked Example: A medical test.
> A disease affects 1% of a population. A test detects it in 95% of people who have it, but also wrongly signals it in 5% of people who do not. Out of 10,000 people, about 100 are ill and 95 of them test positive; of the 9,900 healthy people, about 495 also test positive. So of the 590 positive results, only 95—about 16%—are true cases. Even a “95% accurate” test is mostly wrong when the condition is rare, because the prior matters.
> Added note (not printed in the book): Calculation: 10,000 people; 100 ill, 95 test positive; 9,900 healthy, 495 test positive. P(ill | positive) = 95 / (95 + 495) = 95 / 590 ≈ 16%.

### [ ] Expected value  ·  `term_expected_value`
PDF page 11 · text (term) · 2.2 Probability and Uncertainty

> Expected value. The expected value (or mean) of a random quantity is its long-run average over many repetitions, with each possible value weighted by its probability.

### [ ] Variance and standard deviation  ·  `term_variance_and_standard_deviation`
PDF page 11 · text (term) · 2.2 Probability and Uncertainty

> Variance and standard deviation. Variance measures how widely a random quantity spreads around its mean; it is the average squared distance from the mean. The standard deviation is the square root of the variance and is expressed in the same units as the quantity itself.

### [ ] Covariance and correlation  ·  `term_covariance_and_correlation`
PDF page 11 · text (term) · 2.2 Probability and Uncertainty

> Covariance and correlation. Covariance measures whether two quantities tend to rise and fall together (positive), move in opposite directions (negative), or show no linear relationship (near zero). Correlation is covariance rescaled to lie between −1 and +1, so that the strength of relationships can be compared across different units. A covariance matrix records the covariance of every pair of features.

### [ ] Definition 2.2.2  ·  `def_2.2.2`
PDF page 12 · text (definition) · 2.2 Probability and Uncertainty

> Definition 2.2.2 (Gaussian (normal) distribution). The Gaussian distribution is the symmetric, bell-shaped distribution fully described by its mean, which sets the location of the peak, and its standard deviation, which sets its width. In several dimensions its contours are ellipses whose shape is set by the covariance matrix (Figure 2.2.1). It arises naturally whenever many small, independent effects add together.

### [ ] Definition 2.2.3  ·  `def_2.2.3`
PDF page 12 · text (definition) · 2.2 Probability and Uncertainty

> Definition 2.2.3 (Likelihood and maximum likelihood). The likelihood of a model is the probability it assigns to the data actually observed. Maximum likelihood estimation chooses the model settings that make the observed data most probable. Many standard learning methods, including least-squares regression and logistic regression, are maximum likelihood methods.

### [ ] Objective function  ·  `term_objective_function`
PDF page 12 · text (term) · 2.3 Optimisation

> Objective function. An objective function (or cost function) is the single number that a learning algorithm tries to make as small (or as large) as possible—usually the average loss over the training data, sometimes plus a penalty for complexity.

### [ ] Gradient  ·  `term_gradient`
PDF page 12 · text (term) · 2.3 Optimisation

> Gradient. The gradient of an objective function is the direction in which the objective increases most steeply, together with the rate of that increase. Moving against the gradient is therefore the fastest local way to reduce the objective. At a minimum the gradient is zero: the surface is flat.

### [ ] Definition 2.3.1  ·  `def_2.3.1`
PDF page 12 · text (definition) · 2.3 Optimisation

> Definition 2.3.1 (Convex function). A convex objective has the shape of a single bowl: any line drawn between two points on its surface lies on or above the surface. A convex objective has no misleading local dips, so any minimum found is the best possible one. Linear regression, logistic regression and support vector machines all have convex objectives; neural networks do not.

### [ ] Local and global minimum  ·  `term_local_and_global_minimum`
PDF page 13 · text (term) · 2.3 Optimisation

> Local and global minimum. A global minimum is the lowest point of the objective over all possible settings. A local minimum is a point lower than all its immediate neighbours but not necessarily the lowest overall. Non-convex objectives may have many local minima.

### [ ] Definition 2.3.2  ·  `def_2.3.2`
PDF page 13 · formula (definition) · 2.3 Optimisation

> Definition 2.3.2 (Gradient descent). Gradient descent is the iterative method of minimising an objective by repeatedly taking a small step in the direction opposite to the gradient:
> new weights = old weights − learning rate × gradient   (Equation 2.3.1)

### [ ] Learning rate  ·  `term_learning_rate`
PDF page 13 · text (term) · 2.3 Optimisation

> Learning rate. The learning rate is the hyperparameter that sets the size of each gradient-descent step. If it is too small, training is slow; if it is too large, the steps overshoot the minimum and training may oscillate or diverge (Figure 2.3.1).

### [ ] Stochastic and mini-batch gradient descent  ·  `term_stochastic_and_mini_batch_gradient_descent`
PDF page 13 · text (term) · 2.3 Optimisation

> Stochastic and mini-batch gradient descent. Stochastic gradient descent (SGD) estimates the gradient from a single randomly chosen example instead of the whole dataset, making each step far cheaper. Mini-batch gradient descent uses a small random group of examples—typically tens to hundreds—as a compromise between speed and stability. It is the standard method for training large models.

### [ ] Momentum and adaptive optimisers  ·  `term_momentum_and_adaptive_optimisers`
PDF page 13 · text (term) · 2.3 Optimisation

> Momentum and adaptive optimisers. Momentum is a refinement of gradient descent that keeps a running average of recent steps so that progress continues smoothly through flat or noisy regions. Adaptive optimisers, such as Adam, additionally give each parameter its own automatically adjusted step size.

### [ ] Chapter Summary  ·  `sum_ch2`
PDF page 14 · text (summary) · Chapter 2 Foundations: Data, Probability and Optimisation

> Chapter Summary
> • Data are stored as vectors and matrices; distances measure how alike examples are.
> • Probability expresses uncertainty; Bayes’ theorem updates beliefs with evidence, and priors matter.
> • Learning is optimisation: choose model settings that minimise an objective.
> • Gradient descent and its stochastic variants are the workhorses of modern training; the learning rate is the key setting.

### [ ] Exercises 2.1–2.3  ·  `exercises_ch2`
PDF page 14 · text (exercises) · Chapter 2 Exercises

> 2.1 In the medical-test example, roughly what fraction of positive results are true cases if the disease affects 10% of people?
> 2.2 Explain in words why a convex objective is easier to optimise than a non-convex one.
> 2.3 Describe what happens to gradient descent when the learning rate is far too large, and give an everyday example of positively correlated quantities.

### [ ] txt_008  ·  `txt_008`
PDF page 15 · text (paragraph) · Chapter 3 Linear Models for Regression

> Linear regression is the oldest and still one of the most useful learning methods. It is fast, easy to interpret and often a strong baseline. It also introduces, in their simplest form, ideas that recur throughout the book: a loss function, fitting by minimisation, overfitting and regularisation.

### [ ] Definition 3.1.1  ·  `def_3.1.1`
PDF page 15 · text (definition) · 3.1 The Linear Model

> Definition 3.1.1 (Linear regression). Linear regression is a supervised method that predicts a continuous target as a weighted sum of the input features plus a constant. Each feature is multiplied by its own learned weight, the products are added together, and a fixed intercept is added to the total.

### [ ] Weight  ·  `term_weight`
PDF page 15 · text (term) · 3.1 The Linear Model

> Weight. A weight (or coefficient) is the learned number attached to a feature in a linear model. It states how much the prediction changes when that feature increases by one unit while all other features are held fixed. A positive weight raises the prediction; a negative weight lowers it; a weight near zero means the feature has little influence.

### [ ] Intercept  ·  `term_intercept`
PDF page 15 · text (term) · 3.1 The Linear Model

> Intercept. The intercept (or bias term) is the constant part of a linear model’s prediction: the value predicted when every feature equals zero. It allows the fitted line or plane to sit at any height rather than being forced through the origin.

### [ ] Equation 3.1.1  ·  `txt_009`
PDF page 15 · formula (formula) · 3.1 The Linear Model

> For a single feature the model is simply a straight line:
> predicted value = intercept + weight × feature   (Equation 3.1.1)

### [ ] txt_010  ·  `txt_010`
PDF page 15 · text (paragraph) · 3.1 The Linear Model

> With several features the line becomes a flat plane or hyperplane, but the interpretation of each weight is the same.

### [ ] Residual  ·  `term_residual`
PDF page 15 · text (term) · 3.2 Fitting by Least Squares

> Residual. The residual of an example is the difference between its true target and the model’s prediction. Positive residuals mean the model predicted too low; negative residuals mean it predicted too high. Residuals are drawn as dotted vertical lines in Figure 3.2.1.

### [ ] Mean squared error  ·  `term_mean_squared_error`
PDF page 15 · text (term) · 3.2 Fitting by Least Squares

> Mean squared error. The mean squared error (MSE) is the average of the squared residuals over a dataset. Squaring makes every error positive and penalises large errors much more heavily than small ones.

### [ ] Definition 3.2.1  ·  `def_3.2.1`
PDF page 15 · text (definition) · 3.2 Fitting by Least Squares

> Definition 3.2.1 (Least squares). The method of least squares chooses the weights and intercept that make the mean squared error on the training data as small as possible. For linear regression this best solution can be calculated directly with a standard formula, or found step by step with gradient descent.

### [ ] Worked Example: Reading a fitted model  ·  `ex_reading_a_fitted_model`
PDF page 16 · formula (worked_example) · 3.2 Fitting by Least Squares · fixed by hand

> Worked Example: Reading a fitted model.
> A model for house prices (in thousands of dollars) is fitted on area and age. It learns an intercept of 40, a weight of 2.1 on area in square metres, and a weight of −1.5 on age in years. A 100 m² house aged 20 years is therefore predicted at 40 + 210 −30 = 220 thousand dollars. Each extra square metre adds about $2,100 to the prediction; each additional year of age subtracts about $1,500. If the house actually sold for 235, the residual is +15.
> Added note (not printed in the book): Model (price in thousands of dollars): price = 40 + 2.1 × area (m²) − 1.5 × age (years). Check: 40 + 2.1 × 100 − 1.5 × 20 = 40 + 210 − 30 = 220. Residual = actual − predicted = 235 − 220 = +15.

### [ ] Noise  ·  `term_noise`
PDF page 16 · text (term) · 3.2 Fitting by Least Squares

> Noise. Noise is the part of a target’s variation that cannot be explained by the available features—caused by measurement error, unrecorded factors or genuine randomness. No model, however good, can predict noise; it sets a floor on achievable error.

### [ ] Basis functions  ·  `term_basis_functions`
PDF page 16 · text (term) · 3.3 Flexibility, Underfitting and Overfitting

> Basis functions. Basis functions are fixed transformations of the original features—such as squares, cubes or smooth bumps—added as new columns so that a linear model can describe curved relationships. The model remains linear in its weights, so it is fitted in exactly the same way.

### [ ] Polynomial regression  ·  `term_polynomial_regression`
PDF page 16 · text (term) · 3.3 Flexibility, Underfitting and Overfitting

> Polynomial regression. Polynomial regression is linear regression on powers of a feature (the feature, its square, its cube and so on). The highest power used, the degree, controls how many bends the fitted curve may have.

### [ ] Underfitting  ·  `term_underfitting`
PDF page 16 · text (term) · 3.3 Flexibility, Underfitting and Overfitting

> Underfitting. A model underfits when it is too simple to capture the real pattern in the data. It performs poorly on the training data and on new data alike.

### [ ] Definition 3.3.1  ·  `def_3.3.1`
PDF page 16 · text (definition) · 3.3 Flexibility, Underfitting and Overfitting

> Definition 3.3.1 (Overfitting). A model overfits when it learns the noise and accidental quirks of its particular training sample along with the real pattern. It performs very well on the training data but noticeably worse on new data.

### [ ] txt_011  ·  `txt_011`
PDF page 17 · text (paragraph) · 3.3 Flexibility, Underfitting and Overfitting

> Figure 3.3.1 illustrates both failures on 15 noisy samples of a wave. A straight line cannot follow the curve; a moderate curve captures it well; a very flexible curve passes through every point and swings wildly between them.

### [ ] Bias  ·  `term_bias`
PDF page 17 · text (term) · 3.4 The Bias–Variance Trade-off

> Bias. Bias is the systematic error a model makes because of the simplifying assumptions built into it. If the same kind of model were trained on many different samples, bias is how far its average prediction would still be from the truth. Simple models have high bias.

### [ ] Variance  ·  `term_variance`
PDF page 17 · text (term) · 3.4 The Bias–Variance Trade-off

> Variance. Variance is the error a model makes because it is sensitive to the particular training sample. It measures how much the model’s predictions would change if it were trained on a different sample from the same source. Flexible models have high variance.

### [ ] Definition 3.4.1  ·  `def_3.4.1`
PDF page 17 · text (definition) · 3.4 The Bias–Variance Trade-off

> Definition 3.4.1 (Bias–variance trade-off). The bias–variance trade-off is the principle that a model’s expected error on new data consists of bias, variance and irreducible noise, and that making a model more flexible usually lowers bias while raising variance. The best model lies at the level of complexity where their combined error is smallest (Figure 3.4.1).

### [ ] Definition 3.5.1  ·  `def_3.5.1`
PDF page 17 · text (definition) · 3.5 Regularisation

> Definition 3.5.1 (Regularisation). Regularisation is any technique that discourages a model from becoming unnecessarily complex, usually by adding a penalty for large weights to the training objective. It accepts a small increase in bias in exchange for a larger reduction in variance.

### [ ] Ridge regression  ·  `term_ridge_regression`
PDF page 17 · text (term) · 3.5 Regularisation

> Ridge regression. Ridge regression adds a penalty proportional to the sum of the squared weights. It shrinks all weights smoothly towards zero, stabilises the model when features are strongly correlated, but rarely sets any weight exactly to zero.

### [ ] Lasso regression  ·  `term_lasso_regression`
PDF page 18 · text (term) · 3.5 Regularisation

> Lasso regression. Lasso regression adds a penalty proportional to the sum of the absolute values of the weights. It tends to drive many weights to exactly zero, so it performs automatic feature selection and produces simpler, more interpretable models.

### [ ] Regularisation strength  ·  `term_regularisation_strength`
PDF page 18 · text (term) · 3.5 Regularisation

> Regularisation strength. The regularisation strength is the hyperparameter that controls how heavily the penalty counts relative to fitting the data. Zero means no regularisation; very large values force all weights towards zero. It is chosen using validation data.

### [ ] Standardisation  ·  `term_standardisation`
PDF page 18 · text (term) · 3.5 Regularisation

> Standardisation. Standardisation rescales each feature so that it has an average of zero and a standard deviation of one on the training data. It ensures that features measured in different units—metres and millimetres, dollars and cents—are treated on an equal footing by penalties and distance calculations.

### [ ] Key Idea  ·  `key_3.5`
PDF page 18 · text (key_idea) · 3.5 Regularisation

> Key Idea: Always standardise features before applying ridge or lasso. Otherwise the penalty falls unequally on features merely because of the units in which they happen to be recorded.

### [ ] RMSE and MAE  ·  `term_rmse_and_mae`
PDF page 18 · text (term) · 3.6 Measuring Regression Quality

> RMSE and MAE. The root mean squared error (RMSE) is the square root of the MSE; it is expressed in the units of the target and is sensitive to large errors. The mean absolute error (MAE) is the average size of the residuals ignoring their sign; it is easier to interpret and less affected by occasional extreme errors.

### [ ] Coefficient of determination  ·  `term_coefficient_of_determination`
PDF page 19 · text (term) · 3.6 Measuring Regression Quality

> Coefficient of determination. The coefficient of determination, written R², is the fraction of the variation in the target that the model explains. A value of 1 is a perfect fit; 0 means the model does no better than always predicting the average; negative values mean it does worse.

### [ ] Chapter Summary  ·  `sum_ch3`
PDF page 19 · text (summary) · Chapter 3 Linear Models for Regression

> Chapter Summary
> • Linear regression predicts a weighted sum of features; each weight has a direct interpretation.
> • Least squares chooses the weights that minimise the mean squared error.
> • Too little flexibility underfits; too much overfits. The bias–variance trade-off explains why.
> • Ridge and lasso penalties control overfitting; lasso also selects features.

### [ ] Exercises 3.1–3.4  ·  `exercises_ch3`
PDF page 19 · text (exercises) · Chapter 3 Exercises

> 3.1 Using the house-price model above, predict the price of a 70 m² house aged 5 years.
> 3.2 A model has R² of 0.99 on training data and 0.41 on validation data. Diagnose the problem and suggest two remedies.
> 3.3 Explain why lasso can be used for feature selection but ridge cannot.
> 3.4 Why must features be standardised before regularisation?

### [ ] txt_012  ·  `txt_012`
PDF page 20 · text (paragraph) · Chapter 4 Linear Models for Classification

> In classification the target is a category rather than a number. One could run linear regression on labels coded as 0 and 1, but its outputs would not be valid probabilities and a few extreme examples could drag the boundary far from where it belongs. Logistic regression solves both problems and is the standard linear classifier.

### [ ] Classifier  ·  `term_classifier`
PDF page 20 · text (term) · 4.1 Logistic Regression

> Classifier. A classifier is a model that assigns each input to one of a fixed set of categories, called classes. Many classifiers also report a score or probability expressing their confidence in each class.

### [ ] Definition 4.1.1  ·  `def_4.1.1`
PDF page 20 · text (definition) · 4.1 Logistic Regression

> Definition 4.1.1 (Logistic regression). Logistic regression is a classification method that computes a weighted sum of the features, exactly as linear regression does, and then passes this score through the sigmoid function to obtain the probability that the example belongs to the positive class.

### [ ] Sigmoid function  ·  `term_sigmoid_function`
PDF page 20 · formula (term) · 4.1 Logistic Regression

> Sigmoid function. The sigmoid (or logistic) function converts any real number into a value strictly between 0 and 1. Large positive scores map close to 1, large negative scores close to 0, and a score of zero maps to exactly one half:
> sigmoid(z) = 1 / (1 + e^(−z))   (Equation 4.1.1)

### [ ] Odds and log-odds  ·  `term_odds_and_log_odds`
PDF page 20 · text (term) · 4.1 Logistic Regression

> Odds and log-odds. The odds of an event are its probability divided by the probability that it does not happen; odds of 3 mean “three times as likely to happen as not”. The log-odds is the natural logarithm of the odds. In logistic regression the weighted score is exactly the log-odds of the positive class, so each weight describes how a feature multiplies the odds.

### [ ] Decision threshold  ·  `term_decision_threshold`
PDF page 20 · text (term) · 4.1 Logistic Regression

> Decision threshold. The decision threshold is the probability above which a classifier assigns the positive class. The default is one half, but it can be raised to reduce false alarms or lowered to catch more positives, depending on the costs of each kind of error.

### [ ] Definition 4.1.2  ·  `def_4.1.2`
PDF page 20 · text (definition) · 4.1 Logistic Regression

> Definition 4.1.2 (Decision boundary). The decision boundary is the surface in feature space that separates the regions assigned to different classes. For logistic regression it is a straight line in two dimensions, a flat plane in three, and a hyperplane in general; such a classifier is called linear.

### [ ] Definition 4.2.1  ·  `def_4.2.1`
PDF page 21 · text (definition) · 4.2 Training a Classifier

> Definition 4.2.1 (Cross-entropy loss). Cross-entropy (or log loss) is the standard loss for probabilistic classifiers. It is small when the model gives high probability to the correct class and grows without limit as the model becomes confidently wrong. Minimising cross-entropy is equivalent to maximising the likelihood of the observed labels.

### [ ] Calibration  ·  `term_calibration`
PDF page 21 · text (term) · 4.2 Training a Classifier

> Calibration. A classifier is well calibrated if its stated probabilities match observed frequencies: among all cases to which it assigns a 70% probability, about 70% actually belong to the positive class. Calibration matters whenever probabilities, not just decisions, are used downstream.

### [ ] Linearly separable data  ·  `term_linearly_separable_data`
PDF page 21 · text (term) · 4.2 Training a Classifier

> Linearly separable data. A dataset is linearly separable if a single straight line (or hyperplane) can divide the classes perfectly. On such data an unregularised logistic regression keeps increasing its weights indefinitely, becoming overconfident; a regularisation penalty prevents this.

### [ ] Worked Example: Interpreting a credit model  ·  `ex_interpreting_a_credit_model`
PDF page 21 · formula (worked_example) · 4.2 Training a Classifier

> Worked Example: Interpreting a credit model.
> A logistic model for loan default gives the feature “number of late payments” a weight of 0.4. Raising a feature by one unit adds its weight to the log-odds, which multiplies the odds by about 1.5. So each additional late payment makes default roughly one and a half times as likely in odds terms, all else being equal. A weight of −0.7 on “years with current employer” would instead halve the odds for each additional year.

### [ ] Softmax function  ·  `term_softmax_function`
PDF page 21 · text (term) · 4.3 More Than Two Classes

> Softmax function. The softmax function turns a list of scores, one per class, into a list of probabilities that are all positive and add up to one. Higher scores receive larger probabilities, and the largest score receives the largest share.

### [ ] Definition 4.3.1  ·  `def_4.3.1`
PDF page 22 · text (definition) · 4.3 More Than Two Classes

> Definition 4.3.1 (Softmax (multinomial) regression). Softmax regression extends logistic regression to many classes. It learns a separate weight vector for each class, computes one score per class, and converts the scores into probabilities with the softmax function. It is the standard output layer of neural-network classifiers.

### [ ] One-versus-rest  ·  `term_one_versus_rest`
PDF page 22 · text (term) · 4.3 More Than Two Classes

> One-versus-rest. One-versus-rest is a strategy for multiclass problems that trains one binary classifier per class, each separating that class from all the others, and predicts the class whose classifier is most confident. It allows any binary method to handle many classes.

### [ ] Worked Example: From scores to probabilities  ·  `ex_from_scores_to_probabilities`
PDF page 22 · formula (worked_example) · 4.3 More Than Two Classes

> Worked Example: From scores to probabilities.
> A three-class model outputs scores of 2.0 for “cat”, 1.0 for “dog” and 0.1 for “rabbit”. Softmax converts these to probabilities of about 66%, 24% and 10%. The model predicts “cat”, but it is noticeably less certain than the gap between the raw scores might suggest.

### [ ] Discriminative model  ·  `term_discriminative_model`
PDF page 22 · text (term) · 4.4 Generative and Discriminative Approaches

> Discriminative model. A discriminative model learns the boundary between classes directly—it estimates the probability of each class given the features, without describing how the features themselves are distributed. Logistic regression, support vector machines and most neural networks are discriminative.

### [ ] Generative model  ·  `term_generative_model`
PDF page 22 · text (term) · 4.4 Generative and Discriminative Approaches

> Generative model. A generative model learns how the data of each class are produced—the typical feature values for each class and how common each class is—and then uses Bayes’ theorem to decide which class most probably produced a new example. Naïve Bayes (Chapter 6) is generative.

### [ ] Key Idea  ·  `key_4.4`
PDF page 22 · text (key_idea) · 4.4 Generative and Discriminative Approaches

> Key Idea: Linear and logistic regression follow the same recipe: a weighted sum of features, a function that converts the sum into a prediction of the right kind, and a loss derived from likelihood. This recipe, known as the generalised linear model, extends to counts, durations and other target types.

### [ ] Chapter Summary  ·  `sum_ch4`
PDF page 23 · text (summary) · Chapter 4 Linear Models for Classification

> Chapter Summary
> • Logistic regression converts a linear score into a probability with the sigmoid; its boundary is a hyperplane.
> • It is trained by minimising cross-entropy; weights describe multiplicative changes in odds.
> • Softmax regression and one-versus-rest extend binary classifiers to many classes.
> • Discriminative models learn boundaries; generative models learn how each class produces data.

### [ ] Exercises 4.1–4.4  ·  `exercises_ch4`
PDF page 23 · text (exercises) · Chapter 4 Exercises

> 4.1 Why is linear regression a poor choice for predicting a yes/no outcome?
> 4.2 A spam filter’s threshold is raised from 0.5 to 0.9. What happens to false alarms and to missed spam?
> 4.3 A weight of 0.7 in a logistic model multiplies the odds by about 2. Explain what this means in plain language.
> 4.4 Name one situation where a generative classifier might be preferred over a discriminative one.

### [ ] txt_013  ·  `txt_013`
PDF page 24 · text (paragraph) · Chapter 5 Model Evaluation and Selection

> A model is only as trustworthy as the procedure used to evaluate it. Many models have failed in practice not because the algorithm was poor but because their performance was measured on data that had, directly or indirectly, influenced training. This chapter explains how to split data, which measures to report, and how to choose between models without fooling ourselves.

### [ ] Training set  ·  `term_training_set`
PDF page 24 · text (term) · 5.1 Splitting the Data

> Training set. The training set is the portion of the data used to fit the model’s parameters. The model is allowed to see and adapt to every example in it.

### [ ] Validation set  ·  `term_validation_set`
PDF page 24 · text (term) · 5.1 Splitting the Data

> Validation set. The validation set is a separate portion of the data, not used for fitting, that is used to compare candidate models and choose hyperparameters. Because decisions are made by looking at it, it gradually becomes less reliable as an estimate of true performance.

### [ ] Definition 5.1.1  ·  `def_5.1.1`
PDF page 24 · text (definition) · 5.1 Splitting the Data

> Definition 5.1.1 (Test set). The test set is a final portion of the data, kept completely untouched until all modelling decisions have been made, and used exactly once to estimate how the chosen model will perform on genuinely new data.

### [ ] Definition 5.1.2  ·  `def_5.1.2`
PDF page 24 · text (definition) · 5.1 Splitting the Data

> Definition 5.1.2 (Data leakage). Data leakage occurs when information that would not be available at prediction time, or information from the evaluation data, finds its way into training. Leakage makes a model appear far better than it really is. A classic example is calculating feature averages for scaling on the full dataset before splitting it.

### [ ] Avoid data leakage  ·  `warn_5.1`
PDF page 24 · text (warning) · 5.1 Splitting the Data

> Avoid data leakage: Every step that learns anything from data—scaling, filling missing values, selecting features—must be fitted on the training portion only and then applied unchanged to validation and test data. For time-ordered data, always train on the past and evaluate on the future.

### [ ] Definition 5.2.1  ·  `def_5.2.1`
PDF page 24 · text (definition) · 5.2 Cross-Validation

> Definition 5.2.1 (k-fold cross-validation). k-fold cross-validation divides the training data into k equal parts, called folds. The model is trained k times, each time holding out a different fold for evaluation and training on the rest. The k scores are averaged to give a more reliable estimate than a single split (Figure 5.2.1).

### [ ] Stratified cross-validation  ·  `term_stratified_cross_validation`
PDF page 25 · text (term) · 5.2 Cross-Validation

> Stratified cross-validation. Stratified cross-validation builds the folds so that each one contains the same proportion of every class as the full dataset. It is essential when some classes are rare.

### [ ] Leave-one-out cross-validation  ·  `term_leave_one_out_cross_validation`
PDF page 25 · text (term) · 5.2 Cross-Validation

> Leave-one-out cross-validation. Leave-one-out cross-validation is the extreme case in which each fold contains a single example. It uses the data as fully as possible but requires training as many models as there are examples.

### [ ] Nested cross-validation  ·  `term_nested_cross_validation`
PDF page 25 · text (term) · 5.2 Cross-Validation

> Nested cross-validation. Nested cross-validation places one cross-validation loop, used to tune hyperparameters, inside another, used to estimate final performance. It prevents the optimistic bias that arises when the same folds are used both to choose a model and to report its score.

### [ ] Definition 5.3.1  ·  `def_5.3.1`
PDF page 25 · text (definition) · 5.3 Measuring Classification Performance

> Definition 5.3.1 (Confusion matrix). A confusion matrix is a table that counts, for every combination of true class and predicted class, how many examples fall into that combination. Its diagonal holds correct predictions; every off-diagonal cell is a specific kind of mistake.

### [ ] True/false positives and negatives  ·  `term_true_false_positives_and_negatives`
PDF page 25 · text (term) · 5.3 Measuring Classification Performance

> True/false positives and negatives. In a binary problem, a true positive is a positive case correctly flagged; a false positive (or false alarm) is a negative case wrongly flagged; a false negative (or miss) is a positive case not flagged; and a true negative is a negative case correctly left alone.

### [ ] Accuracy  ·  `term_accuracy`
PDF page 25 · text (term) · 5.3 Measuring Classification Performance

> Accuracy. Accuracy is the fraction of all predictions that are correct. It is easy to understand but misleading when one class is much more common than the other.

### [ ] Definition 5.3.2  ·  `def_5.3.2`
PDF page 26 · text (definition) · 5.3 Measuring Classification Performance

> Definition 5.3.2 (Precision). Precision is the fraction of cases flagged as positive that really are positive. It answers: “When the model raises an alarm, how often is it right?”

### [ ] Definition 5.3.3  ·  `def_5.3.3`
PDF page 26 · text (definition) · 5.3 Measuring Classification Performance

> Definition 5.3.3 (Recall). Recall (or sensitivity) is the fraction of truly positive cases that the model manages to flag. It answers: “Of all the cases we needed to find, how many did we find?”

### [ ] Specificity  ·  `term_specificity`
PDF page 26 · text (term) · 5.3 Measuring Classification Performance

> Specificity. Specificity is the fraction of truly negative cases that the model correctly leaves unflagged.

### [ ] F1 score  ·  `term_f1_score`
PDF page 26 · text (term) · 5.3 Measuring Classification Performance

> F1 score. The F1 score combines precision and recall into one number using their harmonic mean. It is high only when both are high, making it a good single summary for imbalanced problems.

### [ ] Worked Example: Why accuracy can mislead  ·  `ex_why_accuracy_can_mislead`
PDF page 26 · formula (worked_example) · 5.3 Measuring Classification Performance · fixed by hand

> Worked Example: Why accuracy can mislead.
> A fraud detector is tested on 10,000 transactions, 100 of which are fraudulent. It flags 120 transactions, 80 of them truly fraudulent. Accuracy is 99.4%, precision is 67% (80 of 120 alarms are real), recall is 80% (80 of 100 frauds caught), and F1 is about 73%. A useless model that never flags anything would still score 99.0% accuracy—but 0% recall. On imbalanced data, always report precision and recall.
> Added note (not printed in the book): Calculation: TP = 80, FP = 40, FN = 20, TN = 9,860. Accuracy = (80 + 9,860) / 10,000 = 99.4%. Precision = 80 / 120 ≈ 67%. Recall = 80 / 100 = 80%. F1 = harmonic mean of precision and recall ≈ 73%. Never-flag model: accuracy = 9,900 / 10,000 = 99.0%, recall = 0%.

### [ ] Definition 5.3.4  ·  `def_5.3.4`
PDF page 26 · text (definition) · 5.3 Measuring Classification Performance

> Definition 5.3.4 (ROC curve). The receiver operating characteristic (ROC) curve shows how a classifier’s rate of true positives and rate of false alarms change together as its decision threshold is moved from strict to lenient (Figure 5.3.1). A curve that bows towards the top-left corner indicates a strong classifier.

### [ ] AUC  ·  `term_auc`
PDF page 26 · text (term) · 5.3 Measuring Classification Performance

> AUC. The area under the ROC curve (AUC) summarises the curve in one number between 0.5 and 1. It equals the probability that the model gives a randomly chosen positive case a higher score than a randomly chosen negative case: 0.5 is random guessing, 1.0 is perfect ranking.

### [ ] Grid search  ·  `term_grid_search`
PDF page 26 · text (term) · 5.4 Choosing Hyperparameters

> Grid search. Grid search tries every combination of hyperparameter values from a predefined list and keeps the one with the best validation score. It is simple but becomes very expensive as the number of hyperparameters grows.

### [ ] Random search  ·  `term_random_search`
PDF page 26, 27 · text (term) · 5.4 Choosing Hyperparameters

> Random search. Random search tries randomly chosen combinations of hyperparameter values. For the same budget it usually finds better settings than a grid, because in most problems only a few hyperparameters really matter.

### [ ] Bayesian optimisation  ·  `term_bayesian_optimisation`
PDF page 27 · text (term) · 5.4 Choosing Hyperparameters

> Bayesian optimisation. Bayesian optimisation builds a statistical model of how the validation score depends on the hyperparameters and uses it to choose the next combination most likely to improve on the best so far. It is efficient when each training run is costly.

### [ ] Learning curve  ·  `term_learning_curve`
PDF page 27 · text (term) · 5.5 Diagnosing Problems

> Learning curve. A learning curve plots training and validation error against training time or the amount of training data. The size and trend of the gap between the two curves reveal whether a model is underfitting or overfitting.

### [ ] Early stopping  ·  `term_early_stopping`
PDF page 27 · text (term) · 5.5 Diagnosing Problems

> Early stopping. Early stopping halts iterative training at the point where validation error stops improving and keeps the best model seen so far. It is a simple and highly effective way to prevent overfitting (Figure 5.5.1).

### [ ] Chapter Summary  ·  `sum_ch5`
PDF page 28 · text (summary) · Chapter 5 Model Evaluation and Selection

> Chapter Summary
> • Keep training, validation and test data separate; use the test set once.
> • Fit every preprocessing step on training data only to avoid leakage.
> • Use cross-validation when data are limited.
> • Choose measures that match the problem; on imbalanced data, rely on precision, recall, F1 and AUC.

### [ ] Exercises 5.1–5.4  ·  `exercises_ch5`
PDF page 28 · text (exercises) · Chapter 5 Exercises

> 5.1 The fraud model’s threshold is lowered and it now flags 300 transactions, 95 of them fraudulent. Calculate its precision and recall.
> 5.2 Explain why scaling features before splitting the data leaks information.
> 5.3 You have six hyperparameters and budget for 60 training runs. Why might random search beat a grid?
> 5.4 What AUC would a model that outputs random scores achieve, and why?

### [ ] txt_014  ·  `txt_014`
PDF page 29 · text (paragraph) · Chapter 6 Nearest Neighbours and Naïve Bayes

> This chapter presents two classic classifiers built on opposite philosophies. k-nearest neighbours makes almost no assumptions about the data and simply remembers the training examples. Naïve Bayes makes one strong simplifying assumption and in return learns from a single pass over the data. Both remain valuable baselines.

### [ ] Definition 6.1.1  ·  `def_6.1.1`
PDF page 29 · text (definition) · 6.1 k-Nearest Neighbours

> Definition 6.1.1 (k-nearest neighbours). k-nearest neighbours (k-NN) is a method that predicts the target of a new example by finding the k training examples most similar to it. For classification it returns the most common class among those neighbours; for regression it returns the average of their targets.

### [ ] Instance-based (lazy) learning  ·  `term_instance_based_lazy_learning`
PDF page 29 · text (term) · 6.1 k-Nearest Neighbours

> Instance-based (lazy) learning. An instance-based or lazy learner does no work during training beyond storing the examples. All computation is postponed until a prediction is requested, when the stored examples are consulted directly. k-NN is the standard example.

### [ ] Majority vote  ·  `term_majority_vote`
PDF page 29 · text (term) · 6.1 k-Nearest Neighbours

> Majority vote. A majority vote assigns the class that occurs most often among a group of examples or models. In a weighted vote, closer or more reliable voters count for more, which also helps to break ties.

### [ ] Number of neighbours  ·  `term_number_of_neighbours`
PDF page 29 · text (term) · 6.1 k-Nearest Neighbours

> Number of neighbours. The number of neighbours, k, is the key hyperparameter of k-NN. A small k follows every local detail of the data, including noise; a large k averages over a wide area and produces smoother but less detailed boundaries (Figure 6.1.1).

### [ ] Euclidean, Manhattan and cosine distance  ·  `term_euclidean_manhattan_and_cosine_distance`
PDF page 30 · text (term) · 6.1 k-Nearest Neighbours

> Euclidean, Manhattan and cosine distance. The Euclidean distance is the straight-line distance between two points. The Manhattan distance adds up the differences along each feature separately, like walking along city blocks. The cosine distance compares only the directions of two vectors, ignoring their lengths, and is widely used for text and embeddings.

### [ ] Feature scaling  ·  `term_feature_scaling`
PDF page 30 · text (term) · 6.1 k-Nearest Neighbours

> Feature scaling. Feature scaling puts all features on comparable numeric ranges before distances are computed. Without it, a feature measured in thousands (such as income) would overwhelm one measured in single digits (such as number of children), regardless of which is more informative.

### [ ] Worked Example: Classifying a new customer  ·  `ex_classifying_a_new_customer`
PDF page 30 · formula (worked_example) · 6.1 k-Nearest Neighbours

> Worked Example: Classifying a new customer.
> A bank stores past customers described by scaled income and scaled credit history, each labelled “repaid” or “defaulted”. For a new applicant, it finds the five most similar past customers: four repaid and one defaulted. With k = 5 the applicant is classified as likely to repay, and the vote fraction—four in five—gives a rough confidence of 80%.

### [ ] Definition 6.1.2  ·  `def_6.1.2`
PDF page 30 · text (definition) · 6.1 k-Nearest Neighbours

> Definition 6.1.2 (Curse of dimensionality). The curse of dimensionality is the collection of problems that arise as the number of features grows: the space becomes so vast that any realistic dataset covers it only sparsely, and the distances between points become nearly equal, so that the idea of a “nearest” neighbour loses its meaning.

### [ ] Approximate nearest-neighbour search  ·  `term_approximate_nearest_neighbour_search`
PDF page 30 · text (term) · 6.1 k-Nearest Neighbours

> Approximate nearest-neighbour search. Approximate nearest-neighbour search uses specialised index structures to find points that are very close to—but not guaranteed to be exactly—the nearest neighbours, trading a tiny loss of accuracy for very large gains in speed. It underpins modern similarity search and vector databases.

### [ ] Definition 6.2.1  ·  `def_6.2.1`
PDF page 30 · text (definition) · 6.2 Naïve Bayes

> Definition 6.2.1 (Naïve Bayes classifier). A Naïve Bayes classifier is a generative classifier that applies Bayes’ theorem to estimate how probable each class is for a new example, under the simplifying assumption that all features are independent of one another once the class is known.

### [ ] Naïve independence assumption  ·  `term_naive_independence_assumption`
PDF page 30, 31 · text (term) · 6.2 Naïve Bayes

> Naïve independence assumption. The naïve independence assumption states that, within each class, knowing the value of one feature tells us nothing about the value of any other. It is almost never exactly true, but it allows the model to be learned from simple per-feature counts and averages.

### [ ] Prior and posterior probability  ·  `term_prior_and_posterior_probability`
PDF page 31 · text (term) · 6.2 Naïve Bayes

> Prior and posterior probability. The prior probability of a class is how common it is before any features are examined—for example, the proportion of all e-mails that are spam. The posterior probability is the updated probability of the class after the features of a specific example have been taken into account.

### [ ] Gaussian, Bernoulli and multinomial Naïve Bayes  ·  `term_gaussian_bernoulli_and_multinomial_naive_bayes`
PDF page 31 · text (term) · 6.2 Naïve Bayes

> Gaussian, Bernoulli and multinomial Naïve Bayes. These variants differ in how they model each feature within a class. Gaussian Naïve Bayes assumes continuous features follow a bell curve; Bernoulli Naïve Bayes models whether each feature is present or absent; multinomial Naïve Bayes models how many times each feature occurs, as with word counts in a document.

### [ ] Definition 6.2.2  ·  `def_6.2.2`
PDF page 31 · text (definition) · 6.2 Naïve Bayes

> Definition 6.2.2 (Laplace smoothing). Laplace (add-one) smoothing adds a small imaginary count to every feature value in every class before probabilities are calculated. It prevents a value never seen with a class in training from receiving a probability of exactly zero, which would otherwise veto that class outright.

### [ ] Worked Example: Filtering a message  ·  `ex_filtering_a_message`
PDF page 31 · formula (worked_example) · 6.2 Naïve Bayes

> Worked Example: Filtering a message.
> In a training set, 40% of messages are spam. The word “offer” appears in most spam but few genuine messages; the word “meeting” appears in many genuine messages and almost no spam. A new message contains “offer” but not “meeting”. Both clues point the same way, so multiplying the prior by the per-word evidence for each class leaves spam roughly four times more probable than genuine mail. The message is classified as spam with a posterior probability of about 80%.

### [ ] Probability calibration  ·  `term_probability_calibration`
PDF page 31 · text (term) · 6.2 Naïve Bayes

> Probability calibration. Probability calibration is the agreement between a model’s stated probabilities and actual outcome frequencies. Naïve Bayes usually ranks examples well but is poorly calibrated: because it treats correlated clues as independent evidence, it tends to be overconfident.

### [ ] Chapter Summary  ·  `sum_ch6`
PDF page 31, 32 · text (summary) · Chapter 6 Nearest Neighbours and Naïve Bayes

> Chapter Summary
> • k-NN predicts from the labels of the most similar training examples; k controls smoothness.
> • Distance-based methods require scaling and suffer from the curse of dimensionality.
> • Naïve Bayes combines class priors with per-feature evidence under an independence assumption.
> • Laplace smoothing prevents unseen values from vetoing a class.

### [ ] Exercises 6.1–6.4  ·  `exercises_ch6`
PDF page 32 · text (exercises) · Chapter 6 Exercises

> 6.1 Why does k-NN with a single neighbour always classify the training data perfectly?
> 6.2 Give an example of two features that clearly violate the naïve independence assumption.
> 6.3 Explain why scaling is essential for k-NN but unnecessary for Naïve Bayes.
> 6.4 Without Laplace smoothing, what happens when a test e-mail contains a word never seen in spam?

### [ ] txt_015  ·  `txt_015`
PDF page 33 · text (paragraph) · Chapter 7 Trees, Ensembles and Support Vector Machines

> This chapter covers three of the most effective families of supervised learners for structured, tabular data. Decision trees are easy to read and handle mixed feature types. Ensembles of trees—random forests and gradient boosting—are often the most accurate off-the-shelf models available. Support vector machines bring a geometric view of classification and the powerful idea of kernels.

### [ ] Definition 7.1.1  ·  `def_7.1.1`
PDF page 33 · text (definition) · 7.1 Decision Trees

> Definition 7.1.1 (Decision tree). A decision tree is a model that makes predictions by asking a sequence of simple yes/no questions about the features, each answer leading to the next question, until a final answer is reached. It is drawn as an upside-down tree (Figure 7.1.1).

### [ ] Root, internal node and leaf  ·  `term_root_internal_node_and_leaf`
PDF page 33 · text (term) · 7.1 Decision Trees

> Root, internal node and leaf. The root is the first question asked. Each internal node is a later question, usually of the form “is this feature above a threshold?”. Each leaf is an end point that holds a prediction—a class for classification, an average value for regression.

### [ ] Split  ·  `term_split`
PDF page 33 · text (term) · 7.1 Decision Trees

> Split. A split is the question asked at a node, which divides the examples reaching that node into groups. Tree-building algorithms choose, at each node, the feature and threshold whose split best separates the classes.

### [ ] Impurity  ·  `term_impurity`
PDF page 33 · text (term) · 7.1 Decision Trees

> Impurity. Impurity measures how mixed the classes are within a group of examples. It is zero when all examples share one class and largest when the classes are evenly mixed (Figure 7.1.2). The two most common measures are entropy and the Gini index.

### [ ] Entropy  ·  `term_entropy`
PDF page 33, 34 · text (term) · 7.1 Decision Trees

> Entropy. Entropy, borrowed from information theory, measures the average uncertainty about the class of an example drawn at random from a group. It is measured in bits: a group split evenly between two classes has an entropy of one bit; a pure group has zero.

### [ ] Gini index  ·  `term_gini_index`
PDF page 34 · text (term) · 7.1 Decision Trees

> Gini index. The Gini index is the probability that two examples drawn at random from a group belong to different classes. It behaves very similarly to entropy and is slightly faster to compute.

### [ ] Definition 7.1.2  ·  `def_7.1.2`
PDF page 34 · text (definition) · 7.1 Decision Trees

> Definition 7.1.2 (Information gain). Information gain is the reduction in impurity achieved by a split: the impurity of the parent group minus the size-weighted average impurity of the child groups. The tree-building algorithm greedily chooses the split with the largest gain at every node.

### [ ] Pruning  ·  `term_pruning`
PDF page 34 · text (term) · 7.1 Decision Trees

> Pruning. Pruning limits the size of a tree to prevent overfitting. Pre-pruning stops growth early, for example by capping depth or requiring a minimum number of examples per leaf. Post-pruning grows a full tree and then removes branches that do not improve validation performance.

### [ ] Ensemble  ·  `term_ensemble`
PDF page 34 · text (term) · 7.2 Ensemble Methods

> Ensemble. An ensemble is a model formed by combining the predictions of several individual models, called base learners, usually by averaging or voting. A well-built ensemble is more accurate and more stable than any of its members, provided the members are reasonably accurate and make different mistakes.

### [ ] Bootstrap sample  ·  `term_bootstrap_sample`
PDF page 34 · text (term) · 7.2 Ensemble Methods

> Bootstrap sample. A bootstrap sample is a new dataset of the same size as the original, created by drawing examples at random with replacement. Some examples appear several times and about a third do not appear at all; these are called out-of-bag examples.

### [ ] Bagging  ·  `term_bagging`
PDF page 34 · text (term) · 7.2 Ensemble Methods

> Bagging. Bagging (bootstrap aggregating) trains each base learner on its own bootstrap sample and averages their predictions. Because each learner sees slightly different data, their errors partly cancel, reducing variance.

### [ ] Definition 7.2.1  ·  `def_7.2.1`
PDF page 34, 35 · text (definition) · 7.2 Ensemble Methods

> Definition 7.2.1 (Random forest). A random forest is a bagged ensemble of decision trees in which, at every split, each tree may consider only a random subset of the features. This extra randomness makes the trees more different from one another and the ensemble more accurate. Random forests are robust, need little tuning and are a strong default for tabular data.

### [ ] Feature importance  ·  `term_feature_importance`
PDF page 35 · text (term) · 7.2 Ensemble Methods

> Feature importance. Feature importance is a score indicating how much each feature contributes to a model’s predictions, for example by how much it reduces impurity across all the splits in which it is used, or by how much accuracy drops when its values are randomly shuffled.

### [ ] Boosting  ·  `term_boosting`
PDF page 35 · text (term) · 7.2 Ensemble Methods

> Boosting. Boosting builds an ensemble sequentially. Each new base learner concentrates on the examples that the ensemble built so far still gets wrong, so the combined model improves step by step. Boosting mainly reduces bias.

### [ ] Definition 7.2.2  ·  `def_7.2.2`
PDF page 35 · text (definition) · 7.2 Ensemble Methods

> Definition 7.2.2 (Gradient boosting). Gradient boosting is the most widely used form of boosting. Each new small tree is trained to predict the remaining errors of the current ensemble, and its contribution is scaled down by a shrinkage factor (learning rate) before being added. Popular implementations such as XGBoost, LightGBM and CatBoost frequently deliver the best accuracy on tabular data.

### [ ] Hyperplane  ·  `term_hyperplane`
PDF page 35 · text (term) · 7.3 Support Vector Machines

> Hyperplane. A hyperplane is the generalisation of a straight line to any number of dimensions: a line in two dimensions, a flat plane in three, and a flat surface of one fewer dimension in general. It divides the space into two halves.

### [ ] Margin  ·  `term_margin`
PDF page 35 · text (term) · 7.3 Support Vector Machines

> Margin. The margin of a linear classifier is the width of the empty corridor between its decision boundary and the nearest training examples of either class. A wider margin leaves more room for error on new data and tends to generalise better.

### [ ] Definition 7.3.1  ·  `def_7.3.1`
PDF page 35 · text (definition) · 7.3 Support Vector Machines

> Definition 7.3.1 (Support vector machine). A support vector machine (SVM) is a classifier that, among all boundaries that separate the classes, chooses the one with the widest possible margin. Its decision depends only on the few training examples closest to the boundary.

### [ ] Support vectors  ·  `term_support_vectors`
PDF page 35 · text (term) · 7.3 Support Vector Machines

> Support vectors. Support vectors are the training examples that lie on the edge of the margin or inside it. They alone determine the position of the boundary; all other examples could be removed without changing the model (Figure 7.3.1, left).

### [ ] Soft margin  ·  `term_soft_margin`
PDF page 35, 36 · text (term) · 7.3 Support Vector Machines

> Soft margin. A soft-margin SVM allows some training examples to fall inside the margin or on the wrong side, paying a penalty for each violation. The hyperparameter C sets the price of violations: a large C fits the training data tightly; a small C prefers a wide, tolerant margin.

### [ ] Hinge loss  ·  `term_hinge_loss`
PDF page 36 · text (term) · 7.3 Support Vector Machines

> Hinge loss. Hinge loss is the loss used by SVMs. It is zero for examples classified correctly with room to spare, and grows steadily for examples that are inside the margin or misclassified.

### [ ] Definition 7.3.2  ·  `def_7.3.2`
PDF page 36 · text (definition) · 7.3 Support Vector Machines

> Definition 7.3.2 (Kernel and the kernel trick). A kernel is a similarity function that behaves like a dot product in some richer, transformed feature space. The kernel trick lets an algorithm that relies only on dot products, such as the SVM, work in that richer space without ever computing the transformation explicitly, allowing curved decision boundaries at modest cost.

### [ ] Key Idea  ·  `key_7.3`
PDF page 36 · text (key_idea) · 7.3 Support Vector Machines

> Key Idea: Kernels let linear algorithms learn nonlinear patterns. Any method that can be written in terms of similarities between pairs of examples—including ridge regression and principal component analysis—can be “kernelised” in the same way.

### [ ] Chapter Summary  ·  `sum_ch7`
PDF page 37 · text (summary) · Chapter 7 Trees, Ensembles and Support Vector Machines

> Chapter Summary
> • Decision trees split greedily to reduce impurity; pruning controls overfitting.
> • Random forests average many decorrelated trees; boosting adds trees that correct earlier errors.
> • SVMs choose the widest-margin boundary; C trades margin width against training errors.
> • Kernels give linear methods nonlinear power.

### [ ] Exercises 7.1–7.4  ·  `exercises_ch7`
PDF page 37 · text (exercises) · Chapter 7 Exercises

> 7.1 Why are single decision trees unstable, and how do random forests fix this?
> 7.2 Explain why boosting uses shallow trees while random forests use deep ones.
> 7.3 What happens to the SVM boundary if a training example far from the margin is deleted?
> 7.4 Describe the effect of making the RBF kernel width very small.

### [ ] txt_016  ·  `txt_016`
PDF page 38 · text (paragraph) · Chapter 8 Neural Networks

> Neural networks build complex functions by connecting many simple units. A single artificial neuron is little more than a linear model followed by a nonlinear function; the power of a network comes from stacking such units in layers. With enough data and computing power, deep networks have become the leading approach for images, speech and language.

### [ ] Definition 8.1.1  ·  `def_8.1.1`
PDF page 38 · text (definition) · 8.1 From Neurons to Networks

> Definition 8.1.1 (Artificial neuron). An artificial neuron (or unit) computes a weighted sum of its inputs, adds a bias, and passes the result through an activation function to produce a single output. It is loosely inspired by biological neurons, which combine incoming signals and fire when stimulated enough.

### [ ] Perceptron  ·  `term_perceptron`
PDF page 38 · text (term) · 8.1 From Neurons to Networks

> Perceptron. The perceptron is the earliest neural model: a single neuron whose output is 1 if its weighted sum exceeds a threshold and 0 otherwise. Its learning rule adjusts the weights only when it makes a mistake, and is guaranteed to succeed whenever the classes can be separated by a straight line.

### [ ] XOR problem  ·  `term_xor_problem`
PDF page 38 · text (term) · 8.1 From Neurons to Networks

> XOR problem. The XOR problem asks a model to output “yes” when exactly one of two binary inputs is on. No single straight line can separate these cases, so a single perceptron cannot solve it. The problem showed that hidden layers are needed for nonlinear patterns.

### [ ] Layer  ·  `term_layer`
PDF page 38 · text (term) · 8.1 From Neurons to Networks

> Layer. A layer is a group of neurons that all receive the same inputs and operate in parallel. The input layer holds the features, the output layer produces the prediction, and any layers in between are hidden layers, so called because their values are never directly observed.

### [ ] Definition 8.1.2  ·  `def_8.1.2`
PDF page 38 · text (definition) · 8.1 From Neurons to Networks

> Definition 8.1.2 (Multi-layer perceptron). A multi-layer perceptron (MLP), or feed-forward network, is a network of fully connected layers in which information flows in one direction, from input through hidden layers to output (Figure 8.1.1). It can be viewed as a linear model whose input features are themselves learned.

### [ ] Deep learning  ·  `term_deep_learning`
PDF page 38 · text (term) · 8.1 From Neurons to Networks

> Deep learning. Deep learning is machine learning with neural networks that have many hidden layers. Each successive layer builds more abstract features from the previous one—for images, edges become textures, textures become parts, and parts become objects.

### [ ] Definition 8.2.1  ·  `def_8.2.1`
PDF page 39 · text (definition) · 8.2 Activation Functions

> Definition 8.2.1 (Activation function). An activation function is the nonlinear function applied to each neuron’s weighted sum. Without it, any number of stacked layers would collapse into a single linear model; with it, networks can represent highly nonlinear patterns.

### [ ] ReLU  ·  `term_relu`
PDF page 39 · text (term) · 8.2 Activation Functions

> ReLU. The rectified linear unit (ReLU) outputs its input unchanged when it is positive and zero otherwise. It is cheap to compute and does not weaken learning signals for positive inputs, making it the default choice for hidden layers.

### [ ] Sigmoid and tanh  ·  `term_sigmoid_and_tanh`
PDF page 39 · text (term) · 8.2 Activation Functions

> Sigmoid and tanh. The sigmoid squashes its input into the range 0 to 1, and tanh into the range −1 to 1. Both flatten out for large inputs, which can slow learning in deep networks, but the sigmoid remains the natural output for yes/no predictions.

### [ ] Forward pass  ·  `term_forward_pass`
PDF page 40 · text (term) · 8.3 How Networks Learn

> Forward pass. The forward pass is the computation of a network’s output from an input: each layer in turn receives the previous layer’s outputs, forms weighted sums, applies its activation function, and passes the results on.

### [ ] Definition 8.3.1  ·  `def_8.3.1`
PDF page 40 · text (definition) · 8.3 How Networks Learn

> Definition 8.3.1 (Back-propagation). Back-propagation is the algorithm that works out how much each weight in a network contributed to the error, so that every weight can be adjusted in the right direction. It sends an error signal backwards from the output layer through the network, applying the chain rule of calculus layer by layer, and costs only about twice as much as a forward pass.

### [ ] Epoch  ·  `term_epoch`
PDF page 40 · text (term) · 8.3 How Networks Learn

> Epoch. An epoch is one complete pass through the entire training set. Networks are typically trained for many epochs, with the data reshuffled before each one.

### [ ] Batch size  ·  `term_batch_size`
PDF page 40 · text (term) · 8.3 How Networks Learn

> Batch size. The batch size is the number of training examples used to compute each weight update. Small batches give noisy but frequent updates; large batches give smoother but more expensive ones.

### [ ] Worked Example: One training step in words  ·  `ex_one_training_step_in_words`
PDF page 40 · formula (worked_example) · 8.3 How Networks Learn

> Worked Example: One training step in words.
> A network predicts a house is worth $250,000; it sold for $230,000. The forward pass produced this prediction. The loss records an error of $20,000. Back-propagation then traces the error backwards: the output weights that pushed the prediction up are told to shrink slightly, and the hidden units that fed them are told how they, in turn, should change. After the update, the same house would be predicted a little closer to its true price. Repeating this over millions of examples is how a network learns.

### [ ] Weight initialisation  ·  `term_weight_initialisation`
PDF page 40 · text (term) · 8.4 Training Networks Well

> Weight initialisation. Weight initialisation is the choice of starting values for a network’s weights. They must be small, random and appropriately scaled to the size of each layer, so that units begin by learning different things and signals neither explode nor fade as they pass through the layers.

### [ ] Vanishing and exploding gradients  ·  `term_vanishing_and_exploding_gradients`
PDF page 40 · text (term) · 8.4 Training Networks Well

> Vanishing and exploding gradients. Vanishing gradients occur when learning signals become so small as they travel backwards through many layers that the early layers barely learn. Exploding gradients are the opposite problem, where signals grow uncontrollably. Careful initialisation, ReLU activations, normalisation and residual connections all help.

### [ ] Batch normalisation  ·  `term_batch_normalisation`
PDF page 41 · text (term) · 8.4 Training Networks Well

> Batch normalisation. Batch normalisation rescales the values flowing through a layer so that they have a consistent average and spread within each mini-batch. It stabilises and speeds up training of deep networks.

### [ ] Residual connection  ·  `term_residual_connection`
PDF page 41 · text (term) · 8.4 Training Networks Well

> Residual connection. A residual (or skip) connection adds a layer’s input directly to its output, so that the layer only needs to learn a correction. Residual connections make it possible to train networks with hundreds of layers.

### [ ] Definition 8.4.1  ·  `def_8.4.1`
PDF page 41 · text (definition) · 8.4 Training Networks Well

> Definition 8.4.1 (Dropout). Dropout is a regularisation technique that randomly switches off a fraction of the units during each training step, forcing the network not to rely on any single unit. All units are used when making predictions.

### [ ] Data augmentation  ·  `term_data_augmentation`
PDF page 41 · text (term) · 8.4 Training Networks Well

> Data augmentation. Data augmentation creates additional training examples by applying realistic transformations to existing ones—flipping, cropping or recolouring images, or adding noise to audio—so that the model learns to ignore variations that do not change the correct answer.

### [ ] Convolutional neural network  ·  `term_convolutional_neural_network`
PDF page 41 · text (term) · 8.5 Specialised Architectures

> Convolutional neural network. A convolutional neural network (CNN) slides small learned filters across an image, detecting the same local pattern wherever it appears. Sharing filters across positions makes CNNs efficient and naturally suited to images, video and other grid-like data.

### [ ] Recurrent neural network  ·  `term_recurrent_neural_network`
PDF page 41 · text (term) · 8.5 Specialised Architectures

> Recurrent neural network. A recurrent neural network (RNN) processes a sequence one element at a time while carrying forward an internal memory of what it has seen. Variants such as LSTMs and GRUs were long the standard for text, speech and time series.

### [ ] Definition 8.5.1  ·  `def_8.5.1`
PDF page 41 · text (definition) · 8.5 Specialised Architectures

> Definition 8.5.1 (Attention and the transformer). Attention is a mechanism that lets each element of a sequence directly weigh the relevance of every other element when computing its representation. The transformer is an architecture built almost entirely from attention layers; it underlies most modern language models and is increasingly used for images and audio.

### [ ] Inductive bias  ·  `term_inductive_bias`
PDF page 41 · text (term) · 8.5 Specialised Architectures

> Inductive bias. The inductive bias of a model is the set of built-in assumptions that guide it towards certain solutions—for example, a CNN’s assumption that nearby pixels are related and that a pattern means the same thing wherever it appears.

### [ ] Chapter Summary  ·  `sum_ch8`
PDF page 41 · text (summary) · Chapter 8 Neural Networks

> Chapter Summary
> • Neurons compute weighted sums followed by activations; layers of neurons form networks.
> • Hidden layers and nonlinear activations allow networks to learn complex patterns.
> • Back-propagation efficiently assigns responsibility for errors to every weight.
> • Initialisation, normalisation, residual connections and regularisation make deep networks trainable and reliable.

### [ ] Exercises 8.1–8.4  ·  `exercises_ch8`
PDF page 42 · text (exercises) · Chapter 8 Exercises

> 8.1 Explain why a network without activation functions is no more powerful than linear regression.
> 8.2 Why must initial weights be random rather than all equal?
> 8.3 Suggest two data augmentations suitable for photographs of handwritten digits, and one that would be harmful.
> 8.4 Which architecture would you choose for classifying medical images, and why?

### [ ] txt_017  ·  `txt_017`
PDF page 43 · text (paragraph) · Chapter 9 Unsupervised Learning

> Most of the world’s data carry no labels. Unsupervised learning looks for structure in the inputs alone: natural groupings, compact descriptions, and unusual cases. These methods are used to explore data, compress it, visualise it and prepare it for supervised models.

### [ ] Definition 9.1.1  ·  `def_9.1.1`
PDF page 43 · text (definition) · 9.1 Clustering

> Definition 9.1.1 (Clustering). Clustering is the task of dividing a set of examples into groups, called clusters, so that examples within the same cluster are more similar to one another than to examples in other clusters.

### [ ] Centroid  ·  `term_centroid`
PDF page 43 · text (term) · 9.1 Clustering

> Centroid. A centroid is the average position of all examples in a cluster—its centre of mass. It serves as the cluster’s representative or prototype.

### [ ] Definition 9.1.2  ·  `def_9.1.2`
PDF page 43 · text (definition) · 9.1 Clustering

> Definition 9.1.2 (k-means clustering). k-means is a clustering method that partitions the data into a chosen number, k, of clusters by alternating two steps: assign every example to its nearest centroid, then move each centroid to the average of the examples assigned to it. The steps repeat until the assignments stop changing.

### [ ] Within-cluster sum of squares  ·  `term_within_cluster_sum_of_squares`
PDF page 43 · text (term) · 9.1 Clustering

> Within-cluster sum of squares. The within-cluster sum of squares (also called inertia) adds up the squared distance from every example to the centroid of its cluster. It measures how compact the clusters are and is the quantity k-means tries to minimise.

### [ ] Local optimum and initialisation  ·  `term_local_optimum_and_initialisation`
PDF page 43 · text (term) · 9.1 Clustering

> Local optimum and initialisation. k-means always settles down, but possibly at a local optimum—a reasonable but not the best grouping—depending on where the centroids start. The k-means++ initialisation spreads the starting centroids apart and greatly reduces this risk; running the algorithm several times and keeping the best result is standard practice.

### [ ] Elbow method and silhouette score  ·  `term_elbow_method_and_silhouette_score`
PDF page 44 · text (term) · 9.1 Clustering

> Elbow method and silhouette score. The elbow method plots the within-cluster sum of squares against the number of clusters and looks for the point where adding clusters stops giving large improvements. The silhouette score measures, for each example, how much closer it is to its own cluster than to the nearest other cluster; higher average silhouettes indicate better-separated clusters.

### [ ] Worked Example: Segmenting customers  ·  `ex_segmenting_customers`
PDF page 44 · formula (worked_example) · 9.1 Clustering

> Worked Example: Segmenting customers.
> A retailer describes each customer by scaled annual spend and scaled visit frequency, then runs k-means with three clusters. The result reveals three segments: frequent high spenders, occasional high spenders, and frequent low spenders. Each centroid summarises a typical customer of its segment and can guide a different marketing approach.

### [ ] Hierarchical clustering  ·  `term_hierarchical_clustering`
PDF page 44 · text (term) · 9.1 Clustering

> Hierarchical clustering. Hierarchical clustering builds a tree of nested clusters, either by repeatedly merging the two closest groups (agglomerative) or by repeatedly splitting groups (divisive). Cutting the tree at different heights yields different numbers of clusters.

### [ ] Density-based clustering  ·  `term_density_based_clustering`
PDF page 44 · text (term) · 9.1 Clustering

> Density-based clustering. Density-based clustering, such as DBSCAN, defines clusters as regions where examples are densely packed, separated by sparser regions. It can find clusters of any shape and automatically labels isolated points as noise.

### [ ] Mixture model  ·  `term_mixture_model`
PDF page 44 · text (term) · 9.2 Gaussian Mixture Models

> Mixture model. A mixture model describes data as coming from several distinct sources, called components, each with its own distribution. Every example is assumed to have been produced by one component, chosen at random according to fixed mixing proportions.

### [ ] Definition 9.2.1  ·  `def_9.2.1`
PDF page 44 · text (definition) · 9.2 Gaussian Mixture Models

> Definition 9.2.1 (Gaussian mixture model). A Gaussian mixture model (GMM) is a mixture model in which each component is a Gaussian (bell-shaped) distribution with its own centre, spread and orientation. It can describe elliptical clusters of different sizes and gives each example a probability of belonging to each cluster.

### [ ] Soft and hard assignment  ·  `term_soft_and_hard_assignment`
PDF page 44 · text (term) · 9.2 Gaussian Mixture Models

> Soft and hard assignment. A hard assignment places each example in exactly one cluster, as k-means does. A soft assignment instead gives each example a degree of membership in every cluster—for instance 70% in one and 30% in another—as a Gaussian mixture does. These membership probabilities are called responsibilities.

### [ ] Definition 9.2.2  ·  `def_9.2.2`
PDF page 44 · text (definition) · 9.2 Gaussian Mixture Models

> Definition 9.2.2 (Expectation–maximisation). Expectation–maximisation (EM) is the algorithm used to fit mixture models. It alternates between estimating how responsible each component is for each example (the expectation step) and re-estimating each component’s centre, spread and proportion from the examples weighted by those responsibilities (the maximisation step). Each round improves the fit until it stabilises.

### [ ] Dimensionality reduction  ·  `term_dimensionality_reduction`
PDF page 44, 45 · text (term) · 9.3 Dimensionality Reduction

> Dimensionality reduction. Dimensionality reduction is the process of representing data with fewer features while preserving as much of the important information as possible. It aids visualisation, speeds up learning, reduces noise and helps to counter the curse of dimensionality.

### [ ] Definition 9.3.1  ·  `def_9.3.1`
PDF page 45 · text (definition) · 9.3 Dimensionality Reduction

> Definition 9.3.1 (Principal component analysis). Principal component analysis (PCA) finds new, uncorrelated axes—the principal components—ordered by how much of the data’s variation lies along each. Keeping only the first few components gives a compact description of the data that retains most of its variation.

### [ ] Principal component  ·  `term_principal_component`
PDF page 45 · text (term) · 9.3 Dimensionality Reduction

> Principal component. A principal component is a direction in feature space. The first is the direction along which the data vary most; each later one is the direction of greatest remaining variation that is perpendicular to all earlier ones (Figure 9.3.1, left).

### [ ] Explained variance  ·  `term_explained_variance`
PDF page 45 · text (term) · 9.3 Dimensionality Reduction

> Explained variance. The explained variance of a principal component is the share of the data’s total variation that lies along it. A scree plot displays these shares in order and helps decide how many components to keep (Figure 9.3.1, right).

### [ ] Worked Example: Compressing images  ·  `ex_compressing_images`
PDF page 45 · formula (worked_example) · 9.3 Dimensionality Reduction

> Worked Example: Compressing images.
> Each small image of a handwritten digit is described by 64 pixel values. PCA shows that about 20 principal components account for 90% of the variation across the images. Replacing the 64 raw pixels with these 20 components shrinks the data by two-thirds, removes much of the pixel noise, and usually leaves classification accuracy almost unchanged.

### [ ] Reconstruction error  ·  `term_reconstruction_error`
PDF page 45 · text (term) · 9.3 Dimensionality Reduction

> Reconstruction error. Reconstruction error is the difference between the original data and the approximation rebuilt from a reduced representation. Keeping more components lowers it; the goal is to find the smallest representation whose reconstruction error is acceptable.

### [ ] Nonlinear embedding  ·  `term_nonlinear_embedding`
PDF page 45 · text (term) · 9.3 Dimensionality Reduction

> Nonlinear embedding. A nonlinear embedding, produced by methods such as t-SNE and UMAP, maps high-dimensional data to two or three dimensions while trying to keep similar examples close together. These methods are excellent for visualising clusters but distort global distances, so they are used for exploration rather than as model inputs.

### [ ] Autoencoder  ·  `term_autoencoder`
PDF page 46 · text (term) · 9.3 Dimensionality Reduction

> Autoencoder. An autoencoder is a neural network trained to reproduce its input at its output after squeezing it through a narrow hidden layer. The narrow layer learns a compact, nonlinear representation of the data, making autoencoders a flexible generalisation of PCA.

### [ ] Anomaly detection  ·  `term_anomaly_detection`
PDF page 46 · text (term) · 9.3 Dimensionality Reduction

> Anomaly detection. Anomaly detection is the task of identifying examples that differ markedly from the bulk of the data—fraudulent transactions, faulty sensors, unusual network traffic. Unsupervised methods flag points that lie far from every cluster, in low-density regions, or with large reconstruction error.

### [ ] Chapter Summary  ·  `sum_ch9`
PDF page 46 · text (summary) · Chapter 9 Unsupervised Learning

> Chapter Summary
> • Clustering groups similar examples; k-means is simple and fast but assumes compact, round clusters.
> • Gaussian mixtures give soft, elliptical clusters and are fitted by expectation–maximisation.
> • PCA keeps the directions of greatest variation and is the standard linear dimensionality reduction.
> • Scale features before any distance- or variance-based method.

### [ ] Exercises 9.1–9.4  ·  `exercises_ch9`
PDF page 46 · text (exercises) · Chapter 9 Exercises

> 9.1 Why can the within-cluster sum of squares not be used on its own to choose the number of clusters?
> 9.2 Explain why k-means fails on two concentric rings of points, and name a method that succeeds.
> 9.3 A PCA scree plot shows the first two components explain 95% of the variation. What does this suggest about the data?
> 9.4 Describe how PCA followed by logistic regression should be set up to avoid leaking information from the test set.

### [ ] Baseline  ·  `term_baseline`
PDF page 47 · text (term) · A.2 Project Checklist

> Baseline. A baseline is the simplest reasonable model for a task—such as always predicting the average value or the most common class. It gives later, more sophisticated models a reference point against which genuine improvement can be judged.

### [ ] txt_018  ·  `txt_018`
PDF page 47, 48 · text (paragraph) · A.2 Project Checklist

> 1. State the prediction target, the decision it supports, and the measure that reflects success.
> 2. Build a trivial baseline so that later results have context.
> 3. Split data into training, validation and test sets before exploration that could guide modelling; respect time order and grouping.
> 4. Clean data, handle missing values and encode categories, fitting every transformation on training data only.
> 5. Start with a simple, interpretable model; add complexity only when validation results justify it.
> 6. Tune hyperparameters with cross-validation or a validation set.
> 7. Compare training and validation error to diagnose underfitting and overfitting.
> 8. Inspect errors by hand: which examples fail, and why?
> 9. Evaluate the final model once on the test set and report the uncertainty of the estimate.
> 10. After deployment, monitor inputs and performance for drift, and plan for retraining.

### [ ] Definition A.3.1  ·  `def_A.3.1`
PDF page 48 · text (definition) · A.3 Responsible Machine Learning

> Definition A.3.1 (Algorithmic bias). Algorithmic bias is systematic unfairness in a model’s outcomes towards particular groups of people, typically inherited from historical patterns in the training data or from features that act as proxies for sensitive attributes such as gender or ethnicity.

### [ ] Interpretability  ·  `term_interpretability`
PDF page 48 · text (term) · A.3 Responsible Machine Learning

> Interpretability. Interpretability is the degree to which a person can understand why a model made a particular prediction. Inherently interpretable models, such as small trees and linear models, can be read directly; complex models are explained after the fact with tools such as feature-importance scores and example-based explanations.

### [ ] Reproducibility  ·  `term_reproducibility`
PDF page 48 · text (term) · A.3 Responsible Machine Learning

> Reproducibility. Reproducibility is the ability to obtain the same results by repeating an experiment with the same data, code and settings. It requires recording data versions, random seeds, software versions and every hyperparameter.

### [ ] txt_019  ·  `txt_019`
PDF page 48 · text (paragraph) · A.4 Further Reading

> Readers who wish to go further, particularly into the mathematics behind the methods, may consult:
> • G. James, D. Witten, T. Hastie and R. Tibshirani, An Introduction to Statistical Learning, Springer — an accessible, practical next step.
> • T. Hastie, R. Tibshirani and J. Friedman, The Elements of Statistical Learning, 2nd ed., Springer, 2009 — the statistical view in depth.
> • C. M. Bishop, Pattern Recognition and Machine Learning, Springer, 2006 — a thorough probabilistic treatment.
> • K. P. Murphy, Probabilistic Machine Learning: An Introduction, MIT Press, 2022 — a modern, comprehensive reference.
> • I. Goodfellow, Y. Bengio and A. Courville, Deep Learning, MIT Press, 2016 — foundations of neural networks.
> • S. Marsland, Machine Learning: An Algorithmic Perspective, 2nd ed., CRC Press, 2014 —an algorithm-centred introduction with Python code.
