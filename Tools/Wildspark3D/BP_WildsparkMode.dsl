(event `self.ReceiveBeginPlay`
  (for _i (range 5)
    (for _j (range (select `int` _i :`0` 6 :`1` 5 :`2` 5 :`3` 5 :`4` 1 :!type "Integer"))
      (`self.SpawnSpecies` _i)))
  (`KismetSystemLibrary.K2_SetTimer` self "Repopulate" 12.0 true))
(event `Repopulate`
  (for _s (range 5)
    (bind _all (`GameplayStatics.GetAllActorsOfClass` (select `int` _s :`0` "/Game/Wildspark/Blueprints/BP_Drumlo.BP_Drumlo_C" :`1` "/Game/Wildspark/Blueprints/BP_Quillop.BP_Quillop_C" :`2` "/Game/Wildspark/Blueprints/BP_Skelter.BP_Skelter_C" :`3` "/Game/Wildspark/Blueprints/BP_Vesperoo.BP_Vesperoo_C" :`4` "/Game/Wildspark/Blueprints/BP_Monolo.BP_Monolo_C" :!type "Actor Class Reference")))
    ; Companions do not count toward the wild population
    (set `self.WildCount` 0)
    (for _w _all
      (bind (_wc _iswc) (cast `/Game/Wildspark/Blueprints/BP_Creature.BP_Creature_C` _w :!pure true))
      (if (and _iswc (not (`/Game/Wildspark/Blueprints/BP_Creature.Companion` _wc)))
        (set `self.WildCount` (+ (`self.WildCount`) 1))))
    (if (< (`self.WildCount`) (select `int` _s :`0` 6 :`1` 5 :`2` 5 :`3` 5 :`4` 1 :!type "Integer"))
      (`self.SpawnSpecies` _s))))
(fn `SpawnSpecies`
  (params (Index :type Integer))
  (locals (Spot :type "Vector Structure"))
  (bind _mid (select `int` Index :`0` (0 0 0) :`1` (-4200 3800 0) :`2` (4700 -3800 0) :`3` (-4600 -4400 0) :`4` (5000 5000 0) :!type "Vector Structure"))
  (bind _off (`KismetMathLibrary.GetForwardVector` (`KismetMathLibrary.MakeRotator` 0.0 0.0 (`KismetMathLibrary.RandomFloatInRange` 0.0 360.0))))
  (set `local.Spot` (+ _mid (`KismetMathLibrary.Multiply_VectorFloat` _off (* (`KismetMathLibrary.RandomFloatInRange` 0.4 1.0) (select `int` Index :`0` 2600.0 :`1` 1800.0 :`2` 2000.0 :`3` 1900.0 :`4` 500.0 :!type "Float")))))
  (bind (_hit _ok) (`KismetSystemLibrary.LineTraceSingleForObjects` (+ (`local.Spot`) (`KismetMathLibrary.MakeVector` 0.0 0.0 5000.0)) (+ (`local.Spot`) (`KismetMathLibrary.MakeVector` 0.0 0.0 -3000.0)) (`|MakeArray` "ObjectTypeQuery1" :!type "EObjectTypeQuery Enum")))
  (if _ok
    (bind (_b _io _tm _ds _hl) (`GameplayStatics.BreakHitResult` _hit))
    (`|SpawnActorFromClass` (select `int` Index :`0` "/Game/Wildspark/Blueprints/BP_Drumlo.BP_Drumlo_C" :`1` "/Game/Wildspark/Blueprints/BP_Quillop.BP_Quillop_C" :`2` "/Game/Wildspark/Blueprints/BP_Skelter.BP_Skelter_C" :`3` "/Game/Wildspark/Blueprints/BP_Vesperoo.BP_Vesperoo_C" :`4` "/Game/Wildspark/Blueprints/BP_Monolo.BP_Monolo_C" :!type "Actor Class Reference") (`KismetMathLibrary.MakeTransform` (+ _hl (`KismetMathLibrary.MakeVector` 0.0 0.0 150.0)) (struct) (1 1 1)) :`CollisionHandlingOverride` "AlwaysSpawn")))
