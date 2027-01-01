# agua-smartmeter-app

Simple script for reading smart water meter data.

It reads a CSV of meter readings and prints:
- total water usage per meter
- meters that might have a leak (flow that doesn't stop)
- meters with low battery

## Run it

```
python meter.py readings.csv
```

## Tests

```
pip install pytest
pytest
```
