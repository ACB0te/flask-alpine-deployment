curl https://github.com/pablosanchezp/ProyectoFUSO.git

python -m venv venv_flask

source venv_flask/bin/activate

echo "pandas" > requirements.txt
echo "folium" >> requirements.txt
echo "geopy" >> requirements.txt
echo "tqdm" >> requirements.txt
echo "imgkit" >> requirements.txt
echo "flask" >> requirements.txt
echo "memory_profiler" >> requirements.txt

pip install -r requirements.txt

python3 ProyectoFUSO/main.py
