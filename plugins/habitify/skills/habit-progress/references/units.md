# Unit conversion

Convert logs only within the same `unitType`. Convert to the base unit, then to the goal unit:

`value in goal unit = (value × from factor) ÷ to factor`

| unitType | Unit | Symbol | Factor to base |
| --- | --- | --- | --- |
| length | meter | `m` | 1 |
| length | kilometer | `kM` | 1000 |
| length | foot | `ft` | 0.3048 |
| length | yard | `yd` | 0.9144 |
| length | mile | `mi` | 1609.34 |
| length | floor | `floor` | 3 |
| volume | liter | `L` | 1 |
| volume | milliliter | `mL` | 0.001 |
| volume | fluid ounce | `fl oz` | 0.0295735 |
| volume | cup | `cup` | 0.24 |
| duration | second | `sec` | 1 |
| duration | minute | `min` | 60 |
| duration | hour | `hr` | 3600 |
| duration | millisecond | `ms` | 0.001 |
| mass | kilogram | `kg` | 1 |
| mass | gram | `g` | 0.001 |
| mass | milligram | `mg` | 0.000001 |
| mass | microgram | `mcg` | 0.000000001 |
| mass | ounce | `oz` | 0.0283495 |
| mass | pound | `lb` | 0.453592 |
| energy | joule | `J` | 1 |
| energy | kilojoule | `kJ` | 1000 |
| energy | kilocalorie | `kCal` | 4184 |
| energy | calorie | `cal` | 4.184 |
| scalar | rep | `rep` | 1 |
| scalar | step | `step` | 1 |

Example: `500 mL` to liters is `(500 × 0.001) ÷ 1 = 0.5 L`. A log with a missing or unknown unit counts as `rep` / scalar; do not convert it into another unit type.
