"""Dung man choi tu cac khoi da nhap. Chay sau nhap.py."""
import unreal, time
G = '/Game/YenLa'; T0 = time.time(); E = unreal.EditorAssetLibrary
def log(*a): unreal.log_warning('YENLA %.0fs ' % (time.time()-T0)+' '.join(str(x) for x in a))
# man choi
LS = unreal.get_editor_subsystem(unreal.LevelEditorSubsystem); AS = unreal.get_editor_subsystem(unreal.EditorActorSubsystem); MP = G+'/BanDo/YenLa'
log('level', LS.new_level(MP)); V = unreal.Vector; RT = unreal.Rotator
SM = [E.load_asset(a) for a in E.list_assets(G+'/Khoi', True)]; SM = [s for s in SM if isinstance(s, unreal.StaticMesh)]; log('mesh', len(SM))
for s in SM:
    a = AS.spawn_actor_from_class(unreal.StaticMeshActor, V(0, 0, 0), RT(0, 0, 0)); c = a.static_mesh_component; c.set_static_mesh(s); c.set_mobility(unreal.ComponentMobility.STATIC); a.set_actor_label(s.get_name()); a.set_folder_path('Khoi')
    if '_la_' in s.get_name() or '_chu_' in s.get_name() or '_nuoc' in s.get_name(): c.set_collision_enabled(unreal.CollisionEnabled.NO_COLLISION)
sun = AS.spawn_actor_from_class(unreal.DirectionalLight, V(0, 0, 3000), RT(roll=0, pitch=-42, yaw=-155)); c = sun.light_component; c.set_mobility(unreal.ComponentMobility.MOVABLE); c.set_editor_property('intensity', 10.); c.set_editor_property('atmosphere_sun_light', True); c.set_editor_property('use_temperature', True); c.set_editor_property('temperature', 5600.); c.set_editor_property('light_source_angle', .6)
AS.spawn_actor_from_class(unreal.SkyAtmosphere, V(0, 0, 0)); sk = AS.spawn_actor_from_class(unreal.SkyLight, V(0, 0, 1000)); q = sk.light_component; q.set_mobility(unreal.ComponentMobility.MOVABLE); q.set_editor_property('real_time_capture', True)
AS.spawn_actor_from_class(unreal.VolumetricCloud, V(0, 0, 0)); fg = AS.spawn_actor_from_class(unreal.ExponentialHeightFog, V(0, 0, 0)); fg.component.set_editor_property('fog_density', .012)
pp = AS.spawn_actor_from_class(unreal.PostProcessVolume, V(0, 0, 0)); pp.set_editor_property('unbound', True); st = pp.get_editor_property('settings')
for k, v in dict(auto_exposure_min_brightness=.2, auto_exposure_max_brightness=2.6, auto_exposure_bias=.05, vignette_intensity=.2).items():
    try: st.set_editor_property('override_'+k, True); st.set_editor_property(k, v)
    except Exception as e: log('pp', k, e)
pp.set_editor_property('settings', st); AS.spawn_actor_from_class(unreal.PlayerStart, V(-1750, -3300, 110), RT(roll=0, pitch=0, yaw=110)); log('luu', LS.save_current_level()); s = SM[0]; bx = [s.get_bounding_box() for s in SM]; log('BBOX', min(b.min.x for b in bx), min(b.min.y for b in bx), min(b.min.z for b in bx), max(b.max.x for b in bx), max(b.max.y for b in bx), max(b.max.z for b in bx)); log('XONG')
