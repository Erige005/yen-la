import unreal
E = unreal.EditorAssetLibrary; t = E.load_asset('/Game/YenLa/VatLieu/T_Nhieu'); t.set_editor_property('never_stream', True); unreal.log_warning('YENLA nap san %s' % E.save_loaded_asset(t))
