# Volatility Heuristic note

January still feels like a brainstorming month. I scribbled a heuristic that looks for wobble whenever the short EMA crosses the POV for the week. Usually this signal is worthless, but by layering a heatmap of volume spikes it turns into something that might be a small tool for spotting momentum resets.

## Next steps
1. Build a small reporter that logs the heatmap to a local csv.
2. Compare with the same heuristic using 4-hour candles.
