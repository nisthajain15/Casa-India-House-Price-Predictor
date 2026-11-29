from pathlib import Path
import pickle
import pandas as pd
from flask import Flask, render_template, request, jsonify

ROOT = Path(__file__).resolve().parent
with open(ROOT / "house_price_bundle.pkl", "rb") as f:
    bundle = pickle.load(f)

app = Flask(__name__)

@app.get("/")
def home():
    return render_template("index.html")

@app.get("/api/options")
def options():
    return jsonify({
        "cities": bundle["city_options"],
        "property_types": bundle["property_type_options"],
        "facings": bundle["facing_options"],
        "amenities": [a for a in bundle["amenity_classes"] if a != "None"]
    })

@app.post("/api/predict")
def predict():
    try:
        data = request.get_json(force=True)
        raw = pd.DataFrame([{
            "City": data["city"],
            "Property_Type": data["property_type"],
            "BHK": int(data["bhk"]),
            "Size_in_SqFt": float(data["size_sqft"]),
            "Furnished_Status": data["furnished_status"],
            "Floor_No": int(data["floor_no"]),
            "Age_of_Property": int(data["age"]),
            "Nearby_Schools": int(data["nearby_schools"]),
            "Nearby_Hospitals": int(data["nearby_hospitals"]),
            "Public_Transport_Accessibility": data["transport"],
            "Parking_Space": data["parking"],
            "Security": data["security"],
            "Facing": data["facing"],
            "Amenities": data.get("amenities") or ["None"],
        }])

        ohe = bundle["ohe"]
        ohe_out = ohe.transform(raw[bundle["cat_cols"]])
        encoded = pd.DataFrame(ohe_out, columns=ohe.get_feature_names_out(), index=raw.index)
        raw = pd.concat([raw.drop(columns=bundle["cat_cols"]), encoded], axis=1)

        mlb = bundle["mlb"]
        mlb_out = pd.DataFrame(mlb.transform(raw["Amenities"]), columns=mlb.classes_, index=raw.index)
        raw = pd.concat([raw.drop(columns=["Amenities"]), mlb_out], axis=1)

        raw[["Furnished_Status", "Public_Transport_Accessibility"]] = bundle["oe"].transform(
            raw[["Furnished_Status", "Public_Transport_Accessibility"]]
        )
        raw[bundle["num_cols"]] = bundle["scaler_X"].transform(raw[bundle["num_cols"]])
        raw = raw[bundle["feature_columns"]]
        scaled = bundle["model"].predict(raw)
        lakhs = float(bundle["scaler_y"].inverse_transform(scaled.reshape(-1, 1)).ravel()[0])
        return jsonify({"success": True, "price_lakhs": round(lakhs, 2)})
    except Exception as exc:
        return jsonify({"success": False, "error": str(exc)}), 400

if __name__ == "__main__":
    app.run(debug=True, port=5000)
