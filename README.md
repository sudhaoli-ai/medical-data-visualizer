# Medical Data Visualizer

This freeCodeCamp project produces two charts from the medical examination dataset.

![Counts of six examination and lifestyle features by cardiovascular disease status](catplot.png)

The panels show patients without cardiovascular disease (`cardio = 0`) and with it (`cardio = 1`). The bars count people with each recorded feature value. For cholesterol and glucose, 1 means above normal. For overweight, 1 means BMI is greater than 25. For physical activity, smoking, and alcohol use, 1 means the patient reported the activity.

![Pearson correlations among examination variables after cleaning](heatmap.png)

The heatmap excludes records where diastolic pressure exceeds systolic pressure or where height or weight falls outside the middle 95% of that measurement. Each cell shows a Pearson correlation rounded to one decimal place.

## Run the project

With Python 3.12, run these commands from the project directory.

```sh
python -m pip install -r requirements.txt
python main.py
```

The script saves both PNGs and runs the four tests supplied with the [freeCodeCamp starter project](https://github.com/freeCodeCamp/boilerplate-medical-data-visualizer).
