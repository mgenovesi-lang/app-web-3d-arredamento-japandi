import json,os,urllib.request,sys
from percorsi import S; os.chdir(S)
from concurrent.futures import ThreadPoolExecutor
UA={'User-Agent':'Mozilla/5.0'}
def get(u,p=None,n=4):
    for k in range(n):
        try:
            d=urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=120).read()
            if p:
                os.makedirs(os.path.dirname(p),exist_ok=True); open(p,'wb').write(d)
            return d
        except Exception as e: err=e
    print('FAIL',u,err); return None
M="""modern_arm_chair_01 mid_century_lounge_chair modern_wooden_cabinet wooden_display_shelves_01 side_table_01 wooden_stool_02 drawer_cabinet modern_ceiling_lamp_01 small_wooden_table_01
potted_plant_01 potted_plant_02 potted_plant_04 pachira_aquatica_01 calathea_orbifolia_01 fern_02 anthurium_botany_01
ceramic_vase_01 ceramic_vase_02 ceramic_vase_03 ceramic_vase_04 wooden_bowl_01 wooden_bowl_02 carved_wooden_plate wooden_cutting_board wooden_spoon book_encyclopedia_set_01 decorative_book_set_01 desk_lamp_arm_01 wicker_basket_01 wicker_basket_02 gamepad gaming_console chess_set katana_stand_01 antique_katana_01 tea_set_01 concrete_cat_statue carved_wooden_elephant standing_picture_frame_01 Ukulele_01 Camera_01 vintage_spacecraft_instrument rubber_duck_toy portable_cassette_player boombox television_02 classic_laptop alarm_clock_01 wall_clock dartboard treasure_chest retro_multimeter circuit_board stationery_supplies industrial_microscope wooden_lantern_01 wine_bottles_01 lemon croissant round_spectacles binoculars office_notepads vintage_electric_kettle dry_branches_medium_01 marble_bust_01 brass_vase_03 ceramic_pot""".split()
T="""laminate_floor_02 long_white_tiles oak_veneer_02 oak_veneer_04 oak_veneer_05 oak_veneer_01 american_walnut_veneer black_oak_veneer smoked_walnut_veneer tatami_mat rough_linen curly_teddy_natural waffle_pique_cotton hessian_230 knitted_fleece beige_wall_001 white_stucco hinoki_planks poly_wool_herringbone caban terry_cloth ribbed_corduroy plastered_wall_04 terrazzo_tiles interior_tiles clay_roof_tiles_02 cobblestone_floor_04""".split()
def model(i):
    f=json.loads(get(f'https://api.polyhaven.com/files/{i}'))
    b=f['blend']; r='2k' if '2k' in b and i in('modern_arm_chair_01','mid_century_lounge_chair','modern_wooden_cabinet','decorative_book_set_01','potted_plant_02','potted_plant_01','book_encyclopedia_set_01','drawer_cabinet') else '1k'
    e=b[r]['blend']; d=f'assets/models/{i}'
    get(e['url'],f'{d}/{i}.blend')
    for k,v in e.get('include',{}).items(): get(v['url'],f'{d}/{k}')
def tex(i):
    f=json.loads(get(f'https://api.polyhaven.com/files/{i}'))
    for m,a in (('Diffuse','diff'),('nor_gl','nor'),('Rough','rough')):
        if m not in f: print('no',m,i,list(f)); continue
        r='4k' if i in('laminate_floor_02','long_white_tiles') and m=='Diffuse' else '2k'
        get(f[m][r]['jpg']['url'],f'assets/tex/{i}_{a}.jpg')
with ThreadPoolExecutor(10) as ex:
    fs=[ex.submit(model,i) for i in M]+[ex.submit(tex,i) for i in T]
    fs.append(ex.submit(lambda:get(json.loads(get('https://api.polyhaven.com/files/kloofendal_48d_partly_cloudy_puresky'))['hdri']['4k']['hdr']['url'],'assets/hdri/cielo.hdr')))   # le case fuori dalle finestre le fa house/paesaggio.py
    for f in fs:
        try: f.result()
        except Exception as e: print('ERR',repr(e))
