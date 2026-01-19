import pandas as pd
import pickle
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.impute import SimpleImputer
from sklearn.metrics import r2_score, mean_absolute_error

# 1. Load Dataset
print("Membaca dataset...")
try:
    df = pd.read_csv('male_players (legacy).csv', low_memory=False)
    
    if 'fifa_version' in df.columns:
        df = df[df['fifa_version'] == 23]
        # HAPUS DATA KIPER (Wajib biar akurat)
        df = df[df['player_positions'] != 'GK']
        print(f"Data disaring (FIFA 23 & Non-Kiper). Jumlah pemain: {len(df)}")
        
except FileNotFoundError:
    print("Error: File csv tidak ditemukan.")
    exit()

# 2. Seleksi Fitur 
features = [
    'age', 'overall', 'potential', 'wage_eur', 'international_reputation',
    'shooting', 'passing', 'dribbling', 'defending', 'pace', 'physic'
]
target = 'value_eur'

data = df[features + [target]].dropna(subset=[target])

# 3. Preprocessing
imputer = SimpleImputer(strategy='mean')
X = imputer.fit_transform(data[features])
y = data[target].values

# 4. Split & Train
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

print("Sedang melatih model ulang (termasuk Pace & Physic)...")
model = RandomForestRegressor(n_estimators=50, random_state=42)
model.fit(X_train, y_train)

# 5. Evaluasi
y_pred = model.predict(X_test)
r2 = r2_score(y_test, y_pred)
print(f"Selesai! R² Score: {r2:.4f}")

# 6. Simpan Model
with open('football_model_fastapi.pkl', 'wb') as f:
    pickle.dump(model, f)
print("Model berhasil diupdate!")