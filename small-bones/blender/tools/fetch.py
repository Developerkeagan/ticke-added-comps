"""Download every outside model the kit uses into $SB_ASSETS (about 4 GB, so they are not in git).
python3 fetch.py <folder>      then: export SB_ASSETS=<folder>"""
import json,os,sys,urllib.request,zipfile
from concurrent.futures import ThreadPoolExecutor
D=sys.argv[1];H=os.path.dirname(os.path.abspath(__file__));UA={'User-Agent':'SmallBones/1.0 (sci-fi story video)'}
def get(u):return urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=300).read()
def dl(u,f):
    f=D+'/'+f
    if not os.path.exists(f):os.makedirs(os.path.dirname(f),exist_ok=True);open(f+'.t','wb').write(get(u));os.rename(f+'.t',f)
    return f
def obj(m):dl('https://huggingface.co/datasets/allenai/objaverse/resolve/main/'+m['path'],f"glb/{m['id'][:8]}/{m['id'][:8]}.glb")
def ph(a,kind):
    F=json.loads(get('https://api.polyhaven.com/files/'+a))
    if kind=='tex':
        for k in('Diffuse','nor_gl','Rough','Displacement'):dl(F[k]['2k']['jpg']['url'],f'ph/{a}/{k.lower()}.jpg')
    else:g=F['gltf']['2k']['gltf'];dl(g['url'],f'ph/{a}/{a}.gltf');[dl(v['url'],f'ph/{a}/{k}') for k,v in g['include'].items()]
def mh(p):
    lic='ccby' if p in('hair02','hair03','shirts02') else 'cc0';q='makehuman_system_assets' if p.startswith('makehuman') else p
    for u in(f'https://files.makehumancommunity.org/asset_packs/{q}/{q}_{lic}.zip',f'https://files.makehumancommunity.org/functional/{q}.zip'):
        try:f=dl(u,f'mh/{q}.zip');break
        except Exception as e:f=None
    if f:zipfile.ZipFile(f).extractall(f'{D}/mh/x/{q}')
    else:print('could not get',q)
T=[(obj,(m,)) for m in json.load(open(H+'/models.json'))]
T+=[(ph,(a,'tex')) for a in ['concrete_floor_worn_001', 'concrete_wall_008', 'dark_wood', 'metal_plate_02', 'red_laterite_soil_stones', 'red_sand', 'rock_face_03']]+[(ph,(a,'mod')) for a in ['boulder_01', 'desk_lamp_arm_01', 'metal_office_desk', 'modern_arm_chair_01', 'namaqualand_boulder_03', 'namaqualand_boulder_05', 'rock_07', 'rock_09']]
T+=[(dl,(f'https://dl.polyhaven.org/file/ph-assets/HDRIs/hdr/2k/{a}_2k.hdr',f'hdri/{a}.hdr')) for a in ['hangar_interior', 'rogland_clear_night', 'small_empty_room_3', 'small_hangar_01']]
T+=[(mh,(p,)) for p in 'makehuman_system_assets skins01 skins02 suits01 suits02 shirts01 shirts02 hair01 hair02 hair03 eyebrows01 eyelashes01 faceunits01 visemes01 bodyparts05 glasses01 shoes01 pants01 poses01 cheek01 ears01 nose01 hands01 arms01'.split()]
T+=[(dl,('https://assets.science.nasa.gov/content/dam/science/psd/mars/resources/gltf_files/25042_Perseverance.glb','nasa/rover.glb'))]
J='https://raw.githubusercontent.com/mrdoob/three.js/dev/examples/textures/planets/'
T+=[(dl,(J+a,'earth/'+a)) for a in('earth_atmos_2048.jpg','earth_clouds_1024.png','earth_lights_2048.png','earth_normal_2048.jpg','earth_specular_2048.jpg','moon_1024.jpg')]+[(dl,('https://huggingface.co/yuvraj108c/rife-onnx/resolve/main/rife49_ensemble_True_scale_1_sim.onnx','rife/rife49.onnx'))]
def run(t):
    try:t[0](*t[1])
    except Exception as e:print('FAILED',t[1],e)
with ThreadPoolExecutor(6) as p:list(p.map(run,T))
print('Also needed: the MPFB add-on data folder (github.com/makehumancommunity/mpfb2, src/mpfb/data) at',D+'/mpfb/mpfb/data')
