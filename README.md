# CASA India — House Price Predictor

A multi-section luxury-style HTML/CSS/JavaScript website powered by the supplied trained Indian house-price model.

## Run on Windows

1. Extract this ZIP.
2. Open PowerShell in the extracted `Indian-House-Price-Predictor` folder.
3. Create and activate a virtual environment:

```powershell
py -3.11 -m venv .venv
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
```

4. Install packages:

```powershell
python -m pip install -r requirements.txt
```

5. Start the website:

```powershell
python app.py
```

6. Open http://127.0.0.1:5000

Keep the PowerShell window open while using the website. Press Ctrl+C to stop it.

## Project files

- `templates/index.html` — complete website structure
- `static/styles.css` — responsive visual design
- `static/app.js` — form interactions and prediction request
- `app.py` — Flask API and model inference
- `house_price_bundle.pkl` — supplied trained model and preprocessing bundle
- `India_housing_prices.csv` — supplied dataset

The model and its original preprocessing steps are reused. The app reports estimates in ₹ Lakhs. This is an indicative model output, not a formal property valuation. Images and web fonts load from external services, so an internet connection is needed for those visual assets.
