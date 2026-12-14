import urllib.request, urllib.parse, pathlib, json, datetime, time
root=pathlib.Path("scientific");root.mkdir(exist_ok=True)
today=datetime.date.today()
ids={"Mercury":199,"Venus":299,"Earth":399,"Mars":499,"Jupiter":599,"Saturn":699,"Uranus":799,"Neptune":899,"Moon":301,"Pluto":999}
manifest={}
for name,id in ids.items():
    p=dict(format="text",COMMAND=f"'{id}'",CENTER="'500@10'",EPHEM_TYPE="'VECTORS'",START_TIME=f"'{today}'",STOP_TIME=f"'{today+datetime.timedelta(days=30)}'",STEP_SIZE="'1 d'",CSV_FORMAT="'YES'",OUT_UNITS="'AU-D'",REF_PLANE="'ECLIPTIC'",VEC_TABLE="'2'")
    try:
        url="https://ssd.jpl.nasa.gov/api/horizons.api?"+urllib.parse.urlencode(p)
        with urllib.request.urlopen(url,timeout=45) as r: data=r.read(2000000).decode()
        if "$$SOE" not in data or "$$EOE" not in data: raise ValueError("No vectors")
        (root/(name+".txt")).write_text(data)
        manifest[name]={"source":url,"retrieved":str(today)}
    except Exception as e: print(name,e)
    time.sleep(2)
(root/"manifest.json").write_text(json.dumps(manifest,indent=2))
if not manifest: raise SystemExit("No ephemerides retrieved")
