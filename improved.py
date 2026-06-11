from bhume import load, write_predictions
from bhume.baseline import global_median_shift

village = load("data")

preds = global_median_shift(village)

preds["confidence"] = 0.75

write_predictions("data/improved_predictions.geojson", preds)

print("Done:", len(preds))