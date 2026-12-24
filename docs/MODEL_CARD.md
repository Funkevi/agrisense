# AgriSense 0.1.8 model

Pure Python on CPU ([detector.py](../src/detector.py)). Proposals come from six green-excess levels and three joining distances on a 160 × 160 copy. Each proposal is described by 69 values: greenness, edges, surroundings, size, plant color and a 4 × 4 thumbnail. One hidden layer of 16 units separates soil or partial plants, sugar beet and weed. Training uses 3,371 examples from three photos, class weights that balance the three groups, 35 passes, seed 42 and learning rate 0.004 falling to zero. A box is shown at score 0.55 or higher, after removing overlaps above 0.30.

No third-party model or learned weights. Scores are not calibrated. On photo G0022428 it found no beets, see [validation](VALIDATION.md). No treatment, yield or operational use.

## Earlier models

# AgriSense 0.1.5

The active CPU model uses 34 inputs including a bias, four excess-green statistics, width, height and 27 RGB values. Training-only population standardization uses a 0.001 scale floor and clips standardized features to ±5. No trainable parameters are imported. The 40 full-batch steps use seed 42 and learning rate 0.1. Loss fell from 0.69178 to 0.45608. Scores remain uncalibrated. Beet misses are frequent.

## Historical 0.1.3 model

# AgriSense baseline

Development-only CPU smoke experiment. No third-party model or learned weights. Seed 42 initializes a 30-coefficient binary logistic classifier with a bias, box width and height scaled by 256, and a 3 × 3 RGB thumbnail scaled by 255. It trains on all 111 labeled boxes using 40 full-batch gradient steps at learning rate 0.1. A saved state is reloaded to compare the next deterministic update.

At inference the source is resized to 160 × 160. Four-connected groups of at least ten pixels where green exceeds red by more than five and blue by more than ten become proposals. The classifier scores the original image region. A score of 0.5 separates the classes. The score is uncalibrated. Shadows, merged plants, truncated crops, class imbalance and camera variation can cause errors.

No blind test, precision, recall, independent crop count, uncertainty interval or farm-to-farm evaluation exists. No treatment, yield or operational decisions are supported. See [validation](VALIDATION.md).
The packaged baseline assigned all 132 proposals to weed. See [comparison results](VALIDATION.md) before interpreting scores.
