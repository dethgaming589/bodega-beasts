B='/Game/Wildspark/Blueprints/'
def K(n): return '`%s%s.%s_C`'%(B,n,n)
def P(n,v): return '`%s%s.%s`'%(B,n,v)
def cls(n): return '"%s%s.%s_C"'%(B,n,n)
def snd(n): return '"/Game/Wildspark/Audio/%s.%s"'%(n,n)
W='(`|MakeArray` "ObjectTypeQuery1" :!type "EObjectTypeQuery Enum")'
MV='`KismetMathLibrary.MakeVector`'; VF='`KismetMathLibrary.Multiply_VectorFloat`'
def slot(i): return '(select `int` '+i+' :`0` (0 -230 0) :`1` (0 300 0) :`2` (-150 -340 0) :`3` (-150 420 0) :`4` (-60 -480 0) :!type "Vector Structure")'
D={}
D['BP_Creature']=f'''
(event `self.ReceiveBeginPlay`
  (bind _s (`self.K2_GetActorLocation`))
  (set `self.HomeSpot` _s)
  (set `self.BaseNeeded` (`self.CaptureNeeded`))
  (set `self.LevelOffset` (+ (`KismetMathLibrary.RandomIntegerInRange` -1 1) (`KismetMathLibrary.SelectInt` 2 0 (== (`self.SpeciesIndex`) 4))))
  (set `self.Goal` _s)
  (set `self.GroundZ` (- (.z _s) (`self.RideHeight`)))
  (set `self.Age` (`KismetMathLibrary.RandomFloatInRange` 0.0 10.0)))
(event `self.ReceiveTick`
  (params (DeltaSeconds))
  (set `self.Age` (+ (`self.Age`) DeltaSeconds))
  (set `self.Pulse` (`KismetMathLibrary.FMax` 0.0 (- (`self.Pulse`) (* DeltaSeconds 4.0))))
  (`SceneComponent.K2_AddLocalRotation` (`self.Orbit`) (`KismetMathLibrary.MakeRotator` 0.0 0.0 (* DeltaSeconds 70.0)))
  ; Gait: legs swing with the distance actually travelled
  ; Store the step before moving LastSpot: pure nodes are re-read on every use
  (set `self.GaitStep` (`KismetMathLibrary.FMin` 60.0 (`KismetMathLibrary.VSizeXY` (- (`self.K2_GetActorLocation`) (`self.LastSpot`)))))
  (set `self.LastSpot` (`self.K2_GetActorLocation`))
  (set `self.GaitPhase` (+ (`self.GaitPhase`) (* (`self.GaitStep`) (`self.GaitRate`))))
  (set `self.GaitAmount` (`KismetMathLibrary.FInterpTo` (`self.GaitAmount`) (`KismetMathLibrary.FMin` 1.0 (/ (`self.GaitStep`) (`KismetMathLibrary.FMax` 0.01 (* DeltaSeconds 180.0)))) DeltaSeconds 8.0))
  (`PrimitiveComponent.SetCustomPrimitiveDataFloat` 0 (`self.GaitPhase`) :`self` (`self.Shape`))
  (`PrimitiveComponent.SetCustomPrimitiveDataFloat` 1 (`self.GaitAmount`) :`self` (`self.Shape`))
  (if (`self.Companion`)
    ; Companion: trail behind the hunter in a loose formation
    (bind _own (`GameplayStatics.GetPlayerPawn` 0))
    (bind (_boss _okb) (cast {K('BP_Hunter')} _own :!pure true))
    (if _okb
      (bind _lv (`KismetArrayLibrary.Array_Get` ({P('BP_Hunter','LevelUps')} _boss) (`self.SpeciesIndex`)))
      (if (!= _lv (`self.FollowLevel`))
        ; Level changed (or restored from a save): full heal
        (set `self.FollowLevel` _lv)
        (set `self.Health` (+ 30.0 (* 6.0 (`KismetMathLibrary.Conv_IntToDouble` (`self.FollowLevel`)))))))
    (bind _sz (`KismetMathLibrary.SelectFloat` 0.3 (+ 0.5 (* 0.03 (`KismetMathLibrary.Conv_IntToDouble` (`self.FollowLevel`)))) (> (`self.RestTimer`) 0.0)))
    (bind _cs (+ _sz (* (`self.Pulse`) 0.25)))
    (`SceneComponent.SetRelativeScale3D` (`self.Visual`) ({MV} _cs _cs _cs))
    (bind _cme (`self.K2_GetActorLocation`))
    (bind _opos (`Actor.K2_GetActorLocation` _own))
    ; Places at the hunter's sides keep the camera view clear
    (bind _place {slot('(`self.SpeciesIndex`)')})
    (bind _slot (+ _opos ({VF} (`Actor.GetActorForwardVector` _own) (.x _place)) ({VF} (`Actor.GetActorRightVector` _own) (.y _place))))
    (set `self.FaceSpot` _opos)
    (if (> (`self.RestTimer`) 0.0)
      ; Worn out: recover before fighting again
      (set `self.RestTimer` (- (`self.RestTimer`) DeltaSeconds))
      (set `self.Foe` null)
      (set `self.Health` (`KismetMathLibrary.FMin` (+ 30.0 (* 6.0 (`KismetMathLibrary.Conv_IntToDouble` (`self.FollowLevel`)))) (+ (`self.Health`) (* DeltaSeconds (/ (+ 30.0 (* 6.0 (`KismetMathLibrary.Conv_IntToDouble` (`self.FollowLevel`)))) 12.0)))))
      (else
        (set `self.Health` (`KismetMathLibrary.FMin` (+ 30.0 (* 6.0 (`KismetMathLibrary.Conv_IntToDouble` (`self.FollowLevel`)))) (+ (`self.Health`) DeltaSeconds)))
        (`self.UpdateFoe` DeltaSeconds)))
    (bind _fighting (`KismetSystemLibrary.IsValid` (`self.Foe`)))
    (if (and (not _fighting) (> (`KismetMathLibrary.VSizeXY` (- _opos _cme)) 600.0))
      (set `self.Goal` _slot))
    (if (> (`KismetMathLibrary.VSizeXY` (- _opos _cme)) 3000.0)
      (`self.K2_SetActorLocation` _slot))
    (bind _cnow (`self.K2_GetActorLocation`))
    (bind _cflat ({MV} (.x (`self.Goal`)) (.y (`self.Goal`)) (.z _cnow)))
    (bind _left (`KismetMathLibrary.VSizeXY` (- _cflat _cnow)))
    (bind _cnext (`KismetMathLibrary.VInterpTo_Constant` _cnow _cflat DeltaSeconds (`KismetMathLibrary.FMax` (`KismetMathLibrary.SelectFloat` 950.0 260.0 _fighting) (* _left 3.0))))
    (bind (_chit _cok) (`KismetSystemLibrary.LineTraceSingleForObjects` (+ _cnext ({MV} 0.0 0.0 500.0)) (+ _cnext ({MV} 0.0 0.0 -3000.0)) {W}))
    (if _cok
      (bind (_cb _cio _ctm _cds _chl) (`GameplayStatics.BreakHitResult` _chit))
      (set `self.GroundZ` (`KismetMathLibrary.FInterpTo` (`self.GroundZ`) (`KismetMathLibrary.FMax` (.z _chl) -285.0) DeltaSeconds 10.0)))
    (bind _look (`KismetMathLibrary.SelectVector` _cflat ({MV} (.x (`self.FaceSpot`)) (.y (`self.FaceSpot`)) (.z _cnow)) (> _left 30.0)))
    (`self.K2_SetActorRotation` (`KismetMathLibrary.RInterpTo` (`self.K2_GetActorRotation`) (`KismetMathLibrary.FindLookAtRotation` _cnow _look) DeltaSeconds 6.0) false)
    (`self.K2_SetActorLocation` ({MV} (.x _cnext) (.y _cnext) (+ (`self.GroundZ`) (* _sz (`self.RideHeight`)) (* 60.0 (`self.Pulse`)) (* 0.5 (`self.BobHeight`) (`KismetMathLibrary.Abs` (`KismetMathLibrary.Sin` (* (`self.Age`) (`self.BobRate`))))))))
  (elif (`self.Caught`)
    ; Caught: shrink and fly to the hunter
    (set `self.CatchTime` (+ (`self.CatchTime`) DeltaSeconds))
    (bind _k (`KismetMathLibrary.FMax` 0.12 (- 1.0 (* (`self.CatchTime`) 1.5))))
    (`SceneComponent.SetRelativeScale3D` (`self.Visual`) ({MV} _k _k _k))
    (`SceneComponent.K2_AddLocalRotation` (`self.Visual`) (`KismetMathLibrary.MakeRotator` 0.0 0.0 (* DeltaSeconds 900.0)))
    (bind _pw (`GameplayStatics.GetPlayerPawn` 0))
    (`self.K2_SetActorLocation` (`KismetMathLibrary.VInterpTo` (`self.K2_GetActorLocation`) (`Actor.K2_GetActorLocation` _pw) DeltaSeconds (+ 1.0 (* (`self.CatchTime`) 7.0))))
    (if (> (`self.CatchTime`) 1.1)
      (bind _hunter (cast {K('BP_Hunter')} _pw))
      (set {P('BP_Hunter','CatchBonus')} _hunter (* 3 (`self.WildUps`)))
      ({P('BP_Hunter','RegisterCatch')} _hunter (`self.SpeciesIndex`) (`self.SpeciesName`))
      (if (== (`KismetArrayLibrary.Array_Get` ({P('BP_Hunter','Counts')} _hunter) (`self.SpeciesIndex`)) 1)
        ; First of its species joins the party
        (set `self.Companion` true)
        (set `self.Caught` false)
        (set `self.Capture` 0.0)
        (set `self.Goal` (`self.K2_GetActorLocation`))
        (else (`self.K2_DestroyActor`))))
    (else
      ; Wild: roam, flee when hit, hug the ground
      (bind _q (+ 1.0 (* (`self.Pulse`) 0.2)))
      (`SceneComponent.SetRelativeScale3D` (`self.Visual`) ({MV} _q _q _q))
      (set `self.SinceHit` (+ (`self.SinceHit`) DeltaSeconds))
      (set `self.AttackTimer` (- (`self.AttackTimer`) DeltaSeconds))
      (if (> (`self.SinceHit`) 5.0)
        ; Out of combat: match the hunter's team. Locked once a fight starts
        (bind (_whun _okw) (cast {K('BP_Hunter')} (`GameplayStatics.GetPlayerPawn` 0) :!pure true))
        (if _okw
          (set `self.WildUps` (`KismetMathLibrary.Clamp` (+ ({P('BP_Hunter','TeamLevel')} _whun) (`self.LevelOffset`)) 0 11))
          (set `self.CaptureNeeded` (* (`self.BaseNeeded`) (+ 1.0 (* 0.2 (`KismetMathLibrary.Conv_IntToDouble` (`self.WildUps`)))) (+ 1.0 (* 0.12 (`KismetMathLibrary.Conv_IntToDouble` ({P('BP_Hunter','Kinds')} _whun))))))))
      (if (and (< (`self.SinceHit`) 5.0) (<= (`self.AttackTimer`) 0.0))
        (set `self.AttackTimer` (`self.AttackInterval`))
        (`self.ThrowOrb`))
      (if (> (`self.SinceHit`) 2.5)
        (set `self.Capture` (`KismetMathLibrary.FMax` 0.0 (- (`self.Capture`) DeltaSeconds))))
      (set `self.WanderTimer` (- (`self.WanderTimer`) DeltaSeconds))
      (if (<= (`self.WanderTimer`) 0.0)
        (set `self.WanderTimer` (`KismetMathLibrary.RandomFloatInRange` 2.0 6.0))
        (set `self.Goal` (+ (`self.HomeSpot`) ({MV} (`KismetMathLibrary.RandomFloatInRange` -900.0 900.0) (`KismetMathLibrary.RandomFloatInRange` -900.0 900.0) 0.0))))
      (bind _me (`self.K2_GetActorLocation`))
      (bind _flat ({MV} (.x (`self.Goal`)) (.y (`self.Goal`)) (.z _me)))
      (bind _next (`KismetMathLibrary.VInterpTo_Constant` _me _flat DeltaSeconds (`KismetMathLibrary.SelectFloat` (`self.FleeSpeed`) (`self.MoveSpeed`) (< (`self.SinceHit`) 2.5))))
      (bind (_hit _ok) (`KismetSystemLibrary.LineTraceSingleForObjects` (+ _next ({MV} 0.0 0.0 500.0)) (+ _next ({MV} 0.0 0.0 -3000.0)) {W}))
      (if _ok
        (bind (_b _io _tm _ds _hl) (`GameplayStatics.BreakHitResult` _hit))
        (set `self.GroundZ` (`KismetMathLibrary.FInterpTo` (`self.GroundZ`) (`KismetMathLibrary.FMax` (.z _hl) -285.0) DeltaSeconds 10.0)))
      (if (> (`KismetMathLibrary.VSizeXY` (- _flat _me)) 30.0)
        (`self.K2_SetActorRotation` (`KismetMathLibrary.RInterpTo` (`self.K2_GetActorRotation`) (`KismetMathLibrary.FindLookAtRotation` _me _flat) DeltaSeconds 6.0) false))
      (`self.K2_SetActorLocation` ({MV} (.x _next) (.y _next) (+ (`self.GroundZ`) (`self.RideHeight`) (* (`self.BobHeight`) (`KismetMathLibrary.Abs` (`KismetMathLibrary.Sin` (* (`self.Age`) (`self.BobRate`))))))))))))
(fn `ThrowOrb`
  (locals (Aim :type "Vector Structure"))
  (set `local.Aim` (`Actor.K2_GetActorLocation` (`GameplayStatics.GetPlayerPawn` 0)))
  (if (< (`KismetMathLibrary.VSizeXY` (- (`local.Aim`) (`self.K2_GetActorLocation`))) 3000.0)
    ; Usually the hunter, sometimes a follower
    (bind _all (`GameplayStatics.GetAllActorsOfClass` {cls('BP_Creature')}))
    (for _a _all
      (bind (_o _oko) (cast {K('BP_Creature')} _a :!pure true))
      (if _oko
        (if (and ({P('BP_Creature','Companion')} _o) (<= ({P('BP_Creature','RestTimer')} _o) 0.0) (`KismetMathLibrary.RandomBoolWithWeight` 0.2))
          (set `local.Aim` (`Actor.K2_GetActorLocation` _o)))))
    (bind _rot (`KismetMathLibrary.FindLookAtRotation` (`self.K2_GetActorLocation`) (`local.Aim`)))
    (bind _orb (`|SpawnActorFromClass` {cls('BP_WildOrb')} (`KismetMathLibrary.MakeTransform` (+ (`self.K2_GetActorLocation`) ({VF} (`KismetMathLibrary.GetForwardVector` _rot) 110.0)) _rot (1 1 1)) :`CollisionHandlingOverride` "AlwaysSpawn"))
    (set {P('BP_WildOrb','Power')} _orb (* (`self.AttackPower`) (+ 1.0 (* 0.12 (`KismetMathLibrary.Conv_IntToDouble` (`self.WildUps`))))))
    (set `self.Pulse` 1.0)
    (`GameplayStatics.PlaySoundAtLocation` {snd('S_Throw')} (`self.K2_GetActorLocation`))))
(fn `Wound`
  (params (Amount :type "Float"))
  (if (and (`self.Companion`) (<= (`self.RestTimer`) 0.0))
    (set `self.Health` (`KismetMathLibrary.FMax` 0.0 (- (`self.Health`) Amount)))
    (set `self.Pulse` 1.0)
    (if (<= (`self.Health`) 0.0)
      (set `self.RestTimer` 12.0))))
(fn `UpdateFoe`
  (params (Delta :type "Float"))
  (locals (Best :type "Float"))
  (set `self.StrikeCooldown` (`KismetMathLibrary.FMax` 0.0 (- (`self.StrikeCooldown`) Delta)))
  (set `self.ScanTimer` (- (`self.ScanTimer`) Delta))
  (if (<= (`self.ScanTimer`) 0.0)
    ; Pick the nearest wild creature the hunter has already hit
    (set `self.ScanTimer` 0.3)
    (set `self.Foe` null)
    (set `local.Best` 99999.0)
    (bind _all (`GameplayStatics.GetAllActorsOfClass` {cls('BP_Creature')}))
    (for _a _all
      (bind (_o _oko) (cast {K('BP_Creature')} _a :!pure true))
      (if _oko
        (bind _range (`KismetMathLibrary.VSizeXY` (- (`Actor.K2_GetActorLocation` _o) (`self.FaceSpot`))))
        (bind _near (`KismetMathLibrary.VSizeXY` (- (`Actor.K2_GetActorLocation` _o) (`self.K2_GetActorLocation`))))
        (if (and (> ({P('BP_Creature','Capture')} _o) 0.0) (not ({P('BP_Creature','Caught')} _o)) (not ({P('BP_Creature','Companion')} _o)) (< _range 2500.0) (< _near (`local.Best`)))
          (set `local.Best` _near)
          (set `self.Foe` _o)))))
  (if (`KismetSystemLibrary.IsValid` (`self.Foe`))
    ; Surround it and strike
    (bind _foe (`self.Foe`))
    (bind _fpos (`Actor.K2_GetActorLocation` _foe))
    (set `self.FaceSpot` _fpos)
    (set `self.Goal` (+ _fpos ({VF} (`KismetMathLibrary.GetForwardVector` (`KismetMathLibrary.MakeRotator` 0.0 0.0 (* 72.0 (`KismetMathLibrary.Conv_IntToDouble` (`self.SpeciesIndex`))))) 150.0)))
    (if (and (<= (`self.StrikeCooldown`) 0.0) (< (`KismetMathLibrary.VSizeXY` (- _fpos (`self.K2_GetActorLocation`))) 280.0))
      (set `self.StrikeCooldown` 1.1)
      (set `self.Pulse` 1.0)
      ({P('BP_Creature','ReceiveSpark')} _foe (* (`self.StrikePower`) (+ 1.0 (* 0.15 (`KismetMathLibrary.Conv_IntToDouble` (`self.FollowLevel`)))))))))
(fn `ReceiveSpark`
  (params (Power :type "Float"))
  (if (not (`self.Caught`))
    (set `self.Capture` (+ (`self.Capture`) Power))
    (if (> (`self.SinceHit`) 5.0)
      (set `self.AttackTimer` 0.9))
    (set `self.SinceHit` 0.0)
    (set `self.Pulse` 1.0)
    (`GameplayStatics.PlaySound2D` {snd('S_Hit')} 0.7 (+ 0.8 (* 0.7 (/ (`self.Capture`) (`self.CaptureNeeded`)))))
    (bind _dir (`KismetMathLibrary.Normal` (- (`self.K2_GetActorLocation`) (`Actor.K2_GetActorLocation` (`GameplayStatics.GetPlayerPawn` 0)))))
    (set `self.Goal` (+ (`self.K2_GetActorLocation`) ({VF} _dir 1400.0)))
    (bind _ppos (`Actor.K2_GetActorLocation` (`GameplayStatics.GetPlayerPawn` 0)))
    (if (> (`KismetMathLibrary.VSizeXY` (- (`self.K2_GetActorLocation`) _ppos)) 1000.0)
      ; Far enough: circle the hunter instead of escaping the fight
      (set `self.Goal` (+ _ppos ({VF} (`KismetMathLibrary.RotateAngleAxis` _dir 55.0 (0 0 1)) 1000.0))))
    (set `self.WanderTimer` 2.5)
    (if (> (`KismetMathLibrary.VSizeXY` (`self.Goal`)) 8000.0)
      (set `self.Goal` (`self.HomeSpot`)))
    (if (>= (`self.Capture`) (`self.CaptureNeeded`))
      (set `self.Caught` true)
      (`PrimitiveComponent.SetCollisionEnabled` (`self.Body`) "NoCollision")
      (`GameplayStatics.PlaySound2D` {snd('S_Catch')} 0.8))))
'''
D['BP_SparkBolt']=f'''
(event `self.ReceiveHit`
  (params (MyComp) (Other) (OtherComp) (bSelfMoved) (HitLocation) (HitNormal) (NormalImpulse) (Hit))
  (bind (_critter _iscritter) (cast {K('BP_Creature')} Other :!pure true))
  (if _iscritter
    ({P('BP_Creature','ReceiveSpark')} _critter (`self.Power`))
    (bind (_h _ish) (cast {K('BP_Hunter')} (`GameplayStatics.GetPlayerPawn` 0) :!pure true))
    (if _ish
      (set {P('BP_Hunter','HitFlash')} _h 1.0)))
  (`self.K2_DestroyActor`))
'''
D['BP_WildOrb']=f'''
(event `self.ReceiveHit`
  (params (MyComp) (Other) (OtherComp) (bSelfMoved) (HitLocation) (HitNormal) (NormalImpulse) (Hit))
  (`self.K2_DestroyActor`))
(event `self.ReceiveTick`
  (params (DeltaSeconds))
  (if (not (`self.Spent`))
    (bind (_h _okh) (cast {K('BP_Hunter')} (`GameplayStatics.GetPlayerPawn` 0) :!pure true))
    (if _okh
      (if (< (`KismetMathLibrary.VSize` (- (`Actor.K2_GetActorLocation` _h) (`self.K2_GetActorLocation`))) 95.0)
        (set `self.Spent` true)
        ({P('BP_Hunter','TakeHit')} _h (`self.Power`)))))
  (bind _all (`GameplayStatics.GetAllActorsOfClass` {cls('BP_Creature')}))
  (for _a _all
    (bind (_o _oko) (cast {K('BP_Creature')} _a :!pure true))
    (if (and _oko (not (`self.Spent`)))
      (if (and ({P('BP_Creature','Companion')} _o) (<= ({P('BP_Creature','RestTimer')} _o) 0.0) (< (`KismetMathLibrary.VSize` (- (`Actor.K2_GetActorLocation` _o) (`self.K2_GetActorLocation`))) 80.0))
        (set `self.Spent` true)
        ({P('BP_Creature','Wound')} _o (`self.Power`)))))
  (if (`self.Spent`)
    (`self.K2_DestroyActor`)))
'''
def key(k): return '(`KismetMathLibrary.Conv_BoolToDouble` (`PlayerController.IsInputKeyDown` _pc "%s"))'%k
def dec(v,r): return f'(set `self.{v}` (`KismetMathLibrary.FMax` 0.0 (- (`self.{v}`) (* DeltaSeconds {r}))))'
PALS='(select `int` _i '+' '.join(f':`{i}` {cls(n)}' for i,n in enumerate(['BP_Drumlo','BP_Quillop','BP_Skelter','BP_Vesperoo','BP_Monolo']))+' :!type "Actor Class Reference")'
D['BP_Hunter']=f'''
(event `self.ReceiveBeginPlay`
  (`KismetArrayLibrary.Array_Resize` (`self.Counts`) 5)
  (`KismetArrayLibrary.Array_Resize` (`self.LevelUps`) 5)
  (`KismetArrayLibrary.Array_Resize` (`self.XP`) 5)
  (set `CharacterMovementComponent.JumpZVelocity` (`self.CharacterMovement`) 560.0)
  (set `CharacterMovementComponent.AirControl` (`self.CharacterMovement`) 0.6)
  (`self.LoadSettings`)
  (`self.LoadProgress`))
(event `Key|F9`
  (:`Pressed`
    ; Press twice to erase the save and start over
    (if (and (`self.ResetArmed`) (> (`self.BannerTime`) 0.0))
      (`self.StartOver`)
      (else
        (set `self.ResetArmed` true)
        (set `self.Banner` "START OVER?")
        (set `self.BannerSub` "Press F9 again to erase your journal and followers")
        (set `self.BannerTime` 4.0)))))
(event `Key|P`
  (:`Pressed` (`self.OpenMenu`)))
(event `Key|Tab`
  (:`Pressed` (`self.OpenMenu`)))
(event `Key|Escape`
  (:`Pressed` (`self.OpenMenu`)))
(event `Key|V`
  (:`Pressed` (set `self.FirstPerson` (not (`self.FirstPerson`)))))
(event `Key|LeftMouseButton`
  (:`Pressed` (set `self.Firing` true))
  (:`Released` (set `self.Firing` false)))
(event `Key|RightMouseButton`
  (:`Pressed` (set `self.Aiming` true))
  (:`Released` (set `self.Aiming` false)))
(event `Key|SpaceBar`
  (:`Pressed` (`self.Jump`))
  (:`Released` (`self.StopJumping`)))
(event `InputAxisKey|MouseX`
  (params (AxisValue))
  (`self.AddControllerYawInput` (* AxisValue (`self.Sensitivity`))))
(event `InputAxisKey|MouseY`
  (params (AxisValue))
  (`self.AddControllerPitchInput` (* AxisValue -1.0 (`self.Sensitivity`))))
(event `self.ReceiveTick`
  (params (DeltaSeconds))
  (bind _pc (`GameplayStatics.GetPlayerController` 0))
  (if (not (`self.Booted`))
    ; Title screen waits for the first tick so the controller is ready
    (set `self.Booted` true)
    (`self.OpenMenu`))
  (if (not (`self.Started`))
    ; Title screen: drift slowly around the live meadow
    (`self.AddControllerYawInput` (* DeltaSeconds 1.6)))
  ; Movement
  (set `CharacterMovementComponent.MaxWalkSpeed` (`self.CharacterMovement`) (* 620.0 (`self.SpeedScale`) (`KismetMathLibrary.SelectFloat` 1.55 1.0 (`PlayerController.IsInputKeyDown` _pc "LeftShift"))))
  (`self.AddMovementInput` (`self.GetActorForwardVector`) (- {key('W')} {key('S')}))
  (`self.AddMovementInput` (`self.GetActorRightVector`) (- {key('D')} {key('A')}))
  (if (< (.z (`self.K2_GetActorLocation`)) -2000.0)
    (`self.K2_SetActorLocation` (0 0 200) false true))
  ; Timers and blaster feel
  {dec('FireCooldown','1.0')}
  {dec('Kick','7.0')}
  {dec('HitFlash','5.0')}
  {dec('HurtFlash','2.0')}
  (set `self.SinceHurt` (+ (`self.SinceHurt`) DeltaSeconds))
  (if (> (`self.SinceHurt`) 5.0)
    (set `self.Health` (`KismetMathLibrary.FMin` 100.0 (+ (`self.Health`) (* DeltaSeconds 12.0)))))
  {dec('BannerTime','1.0')}
  (set `self.Energy` (`KismetMathLibrary.FMin` (`self.MaxEnergy`) (+ (`self.Energy`) (* DeltaSeconds (`self.Recharge`)))))
  (`CameraComponent.SetFieldOfView` (`self.Eyes`) (`KismetMathLibrary.FInterpTo` (`CameraComponent.FieldOfView` (`self.Eyes`)) (`KismetMathLibrary.SelectFloat` 52.0 95.0 (`self.Aiming`)) DeltaSeconds 14.0))
  (`SceneComponent.K2_SetRelativeLocation` (`self.Blaster`) ({MV} (- 52.0 (* (`self.Kick`) 7.0)) 24.0 (+ -22.0 (* (`self.Kick`) 1.5))))
  ; Camera: over the shoulder, or first person with V
  (bind _fp (`self.FirstPerson`))
  (set `self.CamDist` (`KismetMathLibrary.FInterpTo` (`self.CamDist`) (`KismetMathLibrary.SelectFloat` 0.0 (`KismetMathLibrary.SelectFloat` 230.0 400.0 (`self.Aiming`)) _fp) DeltaSeconds 12.0))
  (set `SpringArmComponent.TargetArmLength` (`self.Boom`) (`self.CamDist`))
  (set `SpringArmComponent.SocketOffset` (`self.Boom`) (`KismetMathLibrary.SelectVector` (0 0 0) (`KismetMathLibrary.SelectVector` (0 65 30) (0 -150 10) (`self.Started`)) _fp))
  (`SceneComponent.SetVisibility` (`self.Blaster`) _fp true)
  (`SceneComponent.SetVisibility` (`self.Figure`) (not _fp) true)
  ; Hunter animation: stride, arm swing, aim
  (bind _spd (`KismetMathLibrary.VSizeXY` (`self.GetVelocity`)))
  (bind _air (`NavMovementComponent.IsFalling` :`self` (`self.CharacterMovement`)))
  (set `self.WalkPhase` (+ (`self.WalkPhase`) (* _spd DeltaSeconds 0.016)))
  (set `self.Swing` (`KismetMathLibrary.FInterpTo` (`self.Swing`) (`KismetMathLibrary.SelectFloat` 30.0 (* 38.0 (`KismetMathLibrary.FMin` 1.0 (/ _spd 500.0)) (`KismetMathLibrary.Sin` (`self.WalkPhase`))) _air) DeltaSeconds 18.0))
  (`SceneComponent.K2_SetRelativeRotation` (`self.LegL`) (`KismetMathLibrary.MakeRotator` 0.0 (`self.Swing`) 0.0))
  (`SceneComponent.K2_SetRelativeRotation` (`self.LegR`) (`KismetMathLibrary.MakeRotator` 0.0 (- 0.0 (`self.Swing`)) 0.0))
  ; Knees fold as each leg swings forward; the elbow follows the arm
  (`SceneComponent.K2_SetRelativeRotation` (`self.ShinL`) (`KismetMathLibrary.MakeRotator` 0.0 (- -4.0 (`KismetMathLibrary.FMax` 0.0 (* 46.0 (/ _spd 700.0) (`KismetMathLibrary.Cos` (`self.WalkPhase`))))) 0.0))
  (`SceneComponent.K2_SetRelativeRotation` (`self.ShinR`) (`KismetMathLibrary.MakeRotator` 0.0 (- -4.0 (`KismetMathLibrary.FMax` 0.0 (* -46.0 (/ _spd 700.0) (`KismetMathLibrary.Cos` (`self.WalkPhase`))))) 0.0))
  (`SceneComponent.K2_SetRelativeRotation` (`self.GloveL`) (`KismetMathLibrary.MakeRotator` 0.0 (+ 14.0 (* 30.0 (`KismetMathLibrary.FMin` 1.0 (/ _spd 500.0)))) 0.0))
  ; Title screen: the hunter turns to greet the player
  (`SceneComponent.K2_SetRelativeRotation` (`self.Figure`) (`KismetMathLibrary.MakeRotator` 0.0 0.0 (`KismetMathLibrary.SelectFloat` 0.0 158.0 (`self.Started`))))
  (`SceneComponent.K2_SetRelativeRotation` (`self.ArmL`) (`KismetMathLibrary.MakeRotator` 0.0 (* -0.8 (`self.Swing`)) 0.0))
  (`SceneComponent.K2_SetRelativeRotation` (`self.GunArm`) (`KismetMathLibrary.MakeRotator` 0.0 (+ (.pitch (`self.GetControlRotation`)) (* 7.0 (`self.Kick`))) 0.0))
  ; Shooting
  (if (and (`self.Firing`) (<= (`self.FireCooldown`) 0.0))
    (if (>= (`self.Energy`) 8.0)
      (set `self.Energy` (- (`self.Energy`) 8.0))
      (set `self.FireCooldown` 0.16)
      (set `self.Kick` 1.0)
      (`GameplayStatics.PlaySound2D` {snd('S_Fire')} 0.45 (`KismetMathLibrary.RandomFloatInRange` 0.94 1.06))
      (bind _eye (+ (`SceneComponent.K2_GetComponentLocation` (`self.Eyes`)) ({VF} (`SceneComponent.GetForwardVector` (`self.Eyes`)) (`self.CamDist`))))
      (bind _far (+ _eye ({VF} (`SceneComponent.GetForwardVector` (`self.Eyes`)) 12000.0)))
      (bind (_hit _ok) (`KismetSystemLibrary.LineTraceSingle` _eye _far "TraceTypeQuery1"))
      (bind (_b _io _tm _ds _hl) (`GameplayStatics.BreakHitResult` _hit))
      (bind _mz (`KismetMathLibrary.SelectVector` (`SceneComponent.K2_GetComponentLocation` (`self.Muzzle`)) (`SceneComponent.K2_GetComponentLocation` (`self.BodyMuzzle`)) (`self.FirstPerson`)))
      (bind _aim (`KismetMathLibrary.FindLookAtRotation` _mz (`KismetMathLibrary.SelectVector` _hl _far _ok)))
      (bind _bolt (`|SpawnActorFromClass` {cls('BP_SparkBolt')} (`KismetMathLibrary.MakeTransform` _mz _aim (1 1 1)) :`CollisionHandlingOverride` "AlwaysSpawn"))
      (set {P('BP_SparkBolt','Power')} _bolt (`self.BoltPower`))
      (else
        (set `self.FireCooldown` 0.35)
        (`GameplayStatics.PlaySound2D` {snd('S_Empty')} 0.6)))))
(fn `OpenMenu`
  (if (not (`self.MenuOpen`))
    (set `self.MenuOpen` true)
    (set `self.Firing` false)
    (set `self.Aiming` false)
    (bind _pc (`GameplayStatics.GetPlayerController` 0))
    (set `HUD.bShowHUD` (`PlayerController.GetHUD` :`self` _pc) false)
    (bind _w (`|CreateWidget` "{B}WBP_WildsparkMenu.WBP_WildsparkMenu_C" _pc))
    (set `self.Menu` _w)
    (`UserWidget.AddToViewport` 10 :`self` _w)
    (`WidgetBlueprintLibrary.SetInputMode_UIOnlyEx` _pc _w)
    (set `PlayerController.bShowMouseCursor` _pc true)
    ; The title keeps the meadow alive; the pause screen freezes it
    (`GameplayStatics.SetGamePaused` (`self.Started`))))
(fn `CloseMenu`
  (if (`self.MenuOpen`)
    (`self.SaveSettings`)
    (set `self.MenuOpen` false)
    (bind _pc (`GameplayStatics.GetPlayerController` 0))
    (if (`KismetSystemLibrary.IsValid` (`self.Menu`))
      (`Widget.RemoveFromParent` :`self` (`self.Menu`)))
    (set `self.Menu` null)
    (`WidgetBlueprintLibrary.SetInputMode_GameOnly` _pc)
    (set `PlayerController.bShowMouseCursor` _pc false)
    (set `HUD.bShowHUD` (`PlayerController.GetHUD` :`self` _pc) true)
    (`GameplayStatics.SetGamePaused` false)
    (if (and (not (`self.Started`)) (> (`self.Kinds`) 0))
      (set `self.BannerTime` 4.5))
    (set `self.Started` true)))
(fn `StartOver`
  ; Erases progress only: volume and sensitivity live in their own slot
  (`GameplayStatics.DeleteGameInSlot` "Wildspark" 0)
  (bind _lvl (`GameplayStatics.GetCurrentLevelName` true))
  (`GameplayStatics.OpenLevel` (`KismetStringLibrary.Conv_StringToName` _lvl)))
(fn `ApplySettings`
  (`GameplayStatics.SetBaseSoundMix` "/Game/Wildspark/Audio/SMX_Wildspark.SMX_Wildspark")
  (`GameplayStatics.SetSoundMixClassOverride` "/Game/Wildspark/Audio/SMX_Wildspark.SMX_Wildspark" "/Game/Wildspark/Audio/SC_Wildspark.SC_Wildspark" (`self.Volume`) 1.0 0.0 true))
(fn `SaveSettings`
  (bind (_sv _oksv) (cast {K('BP_WildsparkSettings')} (`GameplayStatics.CreateSaveGameObject` {cls('BP_WildsparkSettings')}) :!pure true))
  (if _oksv
    (set {P('BP_WildsparkSettings','Volume')} _sv (`self.Volume`))
    (set {P('BP_WildsparkSettings','Sensitivity')} _sv (`self.Sensitivity`))
    (`GameplayStatics.SaveGameToSlot` _sv "WildsparkSettings" 0)))
(fn `LoadSettings`
  (if (`GameplayStatics.DoesSaveGameExist` "WildsparkSettings" 0)
    (bind _raw (`GameplayStatics.LoadGameFromSlot` "WildsparkSettings" 0))
    (bind (_ld _okld) (cast {K('BP_WildsparkSettings')} _raw :!pure true))
    (if _okld
      (set `self.Volume` ({P('BP_WildsparkSettings','Volume')} _ld))
      (set `self.Sensitivity` ({P('BP_WildsparkSettings','Sensitivity')} _ld))))
  (`self.ApplySettings`))
(fn `TakeHit`
  (params (Amount :type "Float"))
  (set `self.Health` (- (`self.Health`) Amount))
  (set `self.SinceHurt` 0.0)
  (set `self.HurtFlash` 1.0)
  (`GameplayStatics.PlaySound2D` {snd('S_Hurt')} 0.8)
  (if (<= (`self.Health`) 0.0)
    ; Knocked out: wake up safe in the meadow, nothing lost
    (set `self.Health` 100.0)
    (set `self.Energy` (`self.MaxEnergy`))
    (`self.K2_SetActorLocation` (0 0 120) false true)
    (set `self.Banner` "KNOCKED OUT")
    (set `self.BannerSub` "Your followers carried you back to the meadow")
    (set `self.BannerTime` 5.0)
    (set `self.ResetArmed` false)))
(fn `RegisterCatch`
  (params (Index :type Integer) (Name :type "String"))
  (`KismetArrayLibrary.Array_Set` (`self.Counts`) Index (+ (`KismetArrayLibrary.Array_Get` (`self.Counts`) Index) 1) true)
  (set `self.Total` (+ (`self.Total`) 1))
  (set `self.BannerTime` 4.5)
  (set `self.ResetArmed` false)
  (if (== (`KismetArrayLibrary.Array_Get` (`self.Counts`) Index) 1)
    (set `self.Kinds` (+ (`self.Kinds`) 1))
    (set `self.Banner` (`KismetStringLibrary.Concat_StrStr` Name " joined you!"))
    (`GameplayStatics.PlaySound2D` {snd('S_Perk')} 0.8)
    (`self.ApplyPerk` Index)
    (if (>= (`self.Kinds`) 5)
      (set `self.Banner` "FIELD JOURNAL COMPLETE!")
      (set `self.BannerSub` "You befriended every creature in Spark Meadow")
      (set `self.BannerTime` 12.0))
    (else
      (set `self.Banner` (`KismetStringLibrary.Concat_StrStr` "Caught " Name))
      (set `self.BannerSub` (`KismetStringLibrary.Concat_StrStr` "Total caught: " (`KismetStringLibrary.Conv_IntToString` (`self.Total`))))))
  (`self.AwardParty` Index)
  (`self.UpdateTeam`)
  (`self.SaveProgress`))
(fn `AwardParty`
  (params (Index :type Integer))
  (set `self.LeveledCount` 0)
  (for _i (range 5)
    ; Everyone already in the party learns from the catch; same species learns more
    (if (and (> (`KismetArrayLibrary.Array_Get` (`self.Counts`) _i) 0) (or (!= _i Index) (> (`KismetArrayLibrary.Array_Get` (`self.Counts`) Index) 1)))
      (`self.GrantXP` _i (+ (select `int` Index :`0` 10 :`1` 12 :`2` 14 :`3` 16 :`4` 40 :!type "Integer") (`KismetMathLibrary.SelectInt` 10 0 (== _i Index)) (`self.CatchBonus`)))))
  (if (> (`self.LeveledCount`) 0)
    (`GameplayStatics.PlaySound2D` {snd('S_Perk')} 0.6 1.25)
    (set `self.BannerSub` (`KismetStringLibrary.Concat_StrStr` (`self.BannerSub`) (`KismetStringLibrary.Concat_StrStr` "   -   Followers leveled up: " (`KismetStringLibrary.Conv_IntToString` (`self.LeveledCount`)))))))
(fn `UpdateTeam`
  (locals (Sum :type Integer))
  ; Average follower level sets how strong wild creatures are
  (set `local.Sum` 0)
  (for _i (range 5)
    (set `local.Sum` (+ (`local.Sum`) (`KismetArrayLibrary.Array_Get` (`self.LevelUps`) _i))))
  (set `self.TeamLevel` (/ (`local.Sum`) (`KismetMathLibrary.Max` 1 (`self.Kinds`)))))
(fn `GrantXP`
  (params (Who :type Integer) (Amount :type Integer))
  (locals (Pool :type Integer) (Lv :type Integer))
  (set `local.Pool` (+ (`KismetArrayLibrary.Array_Get` (`self.XP`) Who) Amount))
  (set `local.Lv` (`KismetArrayLibrary.Array_Get` (`self.LevelUps`) Who))
  (if (and (< (`local.Lv`) 9) (>= (`local.Pool`) (+ 20 (* 10 (`local.Lv`)))))
    (set `self.LeveledCount` (+ (`self.LeveledCount`) 1)))
  ; Level 10 is the cap (9 level-ups)
  (while (and (< (`local.Lv`) 9) (>= (`local.Pool`) (+ 20 (* 10 (`local.Lv`)))))
    (set `local.Pool` (- (`local.Pool`) (+ 20 (* 10 (`local.Lv`)))))
    (set `local.Lv` (+ (`local.Lv`) 1)))
  (`KismetArrayLibrary.Array_Set` (`self.XP`) Who (`local.Pool`) true)
  (`KismetArrayLibrary.Array_Set` (`self.LevelUps`) Who (`local.Lv`) true))
(fn `SaveProgress`
  (bind (_sv _oksv) (cast {K('BP_WildsparkSave')} (`GameplayStatics.CreateSaveGameObject` {cls('BP_WildsparkSave')}) :!pure true))
  (if _oksv
    (set {P('BP_WildsparkSave','Counts')} _sv (`self.Counts`))
    (set {P('BP_WildsparkSave','Total')} _sv (`self.Total`))
    (set {P('BP_WildsparkSave','LevelUps')} _sv (`self.LevelUps`))
    (set {P('BP_WildsparkSave','XP')} _sv (`self.XP`))
    (`GameplayStatics.SaveGameToSlot` _sv "Wildspark" 0)))
(fn `LoadProgress`
  (if (`GameplayStatics.DoesSaveGameExist` "Wildspark" 0)
    (bind _raw (`GameplayStatics.LoadGameFromSlot` "Wildspark" 0))
    (bind (_ld _okld) (cast {K('BP_WildsparkSave')} _raw :!pure true))
    (if _okld
      (set `self.Counts` ({P('BP_WildsparkSave','Counts')} _ld))
      (`KismetArrayLibrary.Array_Resize` (`self.Counts`) 5)
      (set `self.Total` ({P('BP_WildsparkSave','Total')} _ld))
      (set `self.LevelUps` ({P('BP_WildsparkSave','LevelUps')} _ld))
      (set `self.XP` ({P('BP_WildsparkSave','XP')} _ld))
      (`KismetArrayLibrary.Array_Resize` (`self.LevelUps`) 5) ; saves from before levels existed load as level 1
      (`KismetArrayLibrary.Array_Resize` (`self.XP`) 5)
      (for _i (range 5)
        (if (> (`KismetArrayLibrary.Array_Get` (`self.Counts`) _i) 0)
          (set `self.Kinds` (+ (`self.Kinds`) 1))
          (`self.ApplyPerk` _i)
          (bind _place {slot('_i')})
          (bind _pal (`|SpawnActorFromClass` {PALS} (`KismetMathLibrary.MakeTransform` (+ (`self.K2_GetActorLocation`) ({VF} (`self.GetActorForwardVector`) (.x _place)) ({VF} (`self.GetActorRightVector`) (.y _place))) (struct) (1 1 1)) :`CollisionHandlingOverride` "AlwaysSpawn"))
          (bind (_pc _okpc) (cast {K('BP_Creature')} _pal :!pure true))
          (if _okpc
            (set {P('BP_Creature','Companion')} _pc true)
            (`PrimitiveComponent.SetCollisionEnabled` ({P('BP_Creature','Body')} _pc) "NoCollision"))))
      (`self.UpdateTeam`)
      (set `self.Banner` "WELCOME BACK")
      (set `self.BannerSub` "Your journal and followers were restored"))))
(fn `ApplyPerk`
  (params (Index :type Integer))
  (switch `int` Index
    (:`0` (set `self.MaxEnergy` 160.0) (set `self.BannerSub` "Perk: bigger energy cell"))
    (:`1` (set `CharacterMovementComponent.JumpZVelocity` (`self.CharacterMovement`) 950.0) (set `self.BannerSub` "Perk: spring boots, jump much higher"))
    (:`2` (set `self.SpeedScale` 1.35) (set `self.BannerSub` "Perk: swift stride, move faster"))
    (:`3` (set `self.Recharge` 44.0) (set `self.BannerSub` "Perk: moonlit coil, energy recharges twice as fast"))
    (:`4` (set `self.BoltPower` 2.0) (set `self.BannerSub` "Perk: ancient spark, double bolt power"))))
'''
names=['BP_Drumlo','BP_Quillop','BP_Skelter','BP_Vesperoo','BP_Monolo']
CS='(select `int` Index '+' '.join(f':`{i}` {cls(n)}' for i,n in enumerate(names))+' :!type "Actor Class Reference")'
def sel(v,vals,t): return f'(select `int` {v} '+' '.join(f':`{i}` {x}' for i,x in enumerate(vals))+f' :!type "{t}")'
D['BP_WildsparkMode']=f'''
(event `self.ReceiveBeginPlay`
  (for _i (range 5)
    (for _j (range {sel('_i',[6,5,5,5,1],'Integer')})
      (`self.SpawnSpecies` _i)))
  (`KismetSystemLibrary.K2_SetTimer` self "Repopulate" 12.0 true))
(event `Repopulate`
  (for _s (range 5)
    (bind _all (`GameplayStatics.GetAllActorsOfClass` {CS.replace('Index','_s')}))
    ; Companions do not count toward the wild population
    (set `self.WildCount` 0)
    (for _w _all
      (bind (_wc _iswc) (cast {K('BP_Creature')} _w :!pure true))
      (if (and _iswc (not ({P('BP_Creature','Companion')} _wc)))
        (set `self.WildCount` (+ (`self.WildCount`) 1))))
    (if (< (`self.WildCount`) {sel('_s',[6,5,5,5,1],'Integer')})
      (`self.SpawnSpecies` _s))))
(fn `SpawnSpecies`
  (params (Index :type Integer))
  (locals (Spot :type "Vector Structure"))
  (bind _mid {sel('Index',['(0 0 0)','(-4200 3800 0)','(4700 -3800 0)','(-4600 -4400 0)','(5000 5000 0)'],'Vector Structure')})
  (bind _off (`KismetMathLibrary.GetForwardVector` (`KismetMathLibrary.MakeRotator` 0.0 0.0 (`KismetMathLibrary.RandomFloatInRange` 0.0 360.0))))
  (set `local.Spot` (+ _mid ({VF} _off (* (`KismetMathLibrary.RandomFloatInRange` 0.4 1.0) {sel('Index',['2600.0','1800.0','2000.0','1900.0','500.0'],'Float')}))))
  (bind (_hit _ok) (`KismetSystemLibrary.LineTraceSingleForObjects` (+ (`local.Spot`) ({MV} 0.0 0.0 5000.0)) (+ (`local.Spot`) ({MV} 0.0 0.0 -3000.0)) {W}))
  (if _ok
    (bind (_b _io _tm _ds _hl) (`GameplayStatics.BreakHitResult` _hit))
    (`|SpawnActorFromClass` {CS} (`KismetMathLibrary.MakeTransform` (+ _hl ({MV} 0.0 0.0 150.0)) (struct) (1 1 1)) :`CollisionHandlingOverride` "AlwaysSpawn")))
'''
F='"/Engine/EngineFonts/Roboto.Roboto"'
def col(r,g,b,a=1): return f'(struct :`R` {r} :`G` {g} :`B` {b} :`A` {a})'
WH=col(1,1,1); GO=col(1,.72,.2); CY=col(.3,.9,1); DK=col(.02,.03,.07,.62)
def rect(c,x,y,w,h): return f'(`self.DrawRect` {c} {x} {y} {w} {h})'
def text(t,c,x,y,s): return f'(`self.DrawText` {t} {c} {x} {y} {F} (* _u {s}))'
n=[0]
def ctext(t,c,y,s):
    n[0]+=1; v=f'_tw{n[0]}'; g=f'_th{n[0]}'
    return f'(bind ({v} {g}) (`self.GetTextSize` {t} {F} (* _u {s})))\n  '+text(t,c,f'(- _cx (* {v} 0.5))',y,s)
def H(v): return '('+P('BP_Hunter',v)+' _h)'
def C(v): return '('+P('BP_Creature',v)+' _c)'
sp=[('Drumlo','meadow'),('Quillop','pond'),('Skelter','amber ridge'),('Vesperoo','glow grove'),('Monolo','stone summit')]
rows=''
for i,(a,b) in enumerate(sp):
    cnt=f'(`KismetArrayLibrary.Array_Get` {H("Counts")} {i})'
    y=f'(* _u {84+i*34}.0)'
    lvl=f'(`KismetArrayLibrary.Array_Get` {H("LevelUps")} {i})'
    xp=f'(`KismetArrayLibrary.Array_Get` {H("XP")} {i})'
    D2='`KismetMathLibrary.Conv_IntToDouble`'
    s=f'(`KismetMathLibrary.SelectString` (`KismetStringLibrary.Concat_StrStr` (`KismetStringLibrary.Concat_StrStr` "{a}  Lv " (`KismetStringLibrary.Conv_IntToString` (+ {lvl} 1))) (`KismetStringLibrary.Concat_StrStr` "   x" (`KismetStringLibrary.Conv_IntToString` {cnt}))) "???  -  {b}" (> {cnt} 0))'
    c=f'(`KismetMathLibrary.SelectColor` {GO} {col(.75,.8,.9)} (> {cnt} 0))'
    rows+='  '+text(s,c,'(* _u 44.0)',y,1.5)+'\n'
    yb=f'(* _u {108+i*34}.0)'
    fill=f'(`KismetMathLibrary.SelectFloat` 1.0 (/ ({D2} {xp}) (+ 20.0 (* 10.0 ({D2} {lvl})))) (>= {lvl} 9))'
    rows+=f'  (if (> {cnt} 0)\n    '+rect(DK,'(* _u 44.0)',yb,'(* _u 290.0)','(* _u 4.0)')+'\n    '+rect(CY,'(* _u 44.0)',yb,f'(* _u 290.0 {fill})','(* _u 4.0)')+')\n'
D['BP_HunterHUD']=f'''
(event `self.ReceiveDrawHUD`
  (params (SizeX) (SizeY))
  (bind _h (cast {K('BP_Hunter')} (`GameplayStatics.GetPlayerPawn` 0)))
  (bind _sx (`KismetMathLibrary.Conv_IntToDouble` SizeX))
  (bind _sy (`KismetMathLibrary.Conv_IntToDouble` SizeY))
  (bind _u (/ _sy 1080.0))
  (bind _cx (* _sx 0.5))
  (bind _cy (* _sy 0.5))
  (`self.DrawRect` (`KismetMathLibrary.MakeColor` 0.9 0.05 0.03 (* 0.35 {H('HurtFlash')})) 0.0 0.0 _sx _sy)
  ; Crosshair
  (bind _cc (`KismetMathLibrary.SelectColor` {GO} {WH} (> {H('HitFlash')} 0.0)))
  {rect('_cc','(- _cx (* _u 18.0))','(- _cy _u)','(* _u 11.0)','(* _u 2.5)')}
  {rect('_cc','(+ _cx (* _u 7.0))','(- _cy _u)','(* _u 11.0)','(* _u 2.5)')}
  {rect('_cc','(- _cx _u)','(- _cy (* _u 18.0))','(* _u 2.5)','(* _u 11.0)')}
  {rect('_cc','(- _cx _u)','(+ _cy (* _u 7.0))','(* _u 2.5)','(* _u 11.0)')}
  ; Energy bar
  {rect(DK,'(- _cx (* _u 184.0))','(- _sy (* _u 74.0))','(* _u 368.0)','(* _u 30.0)')}
  {rect(CY,'(- _cx (* _u 180.0))','(- _sy (* _u 70.0))','(* _u 360.0 (/ '+H('Energy')+' '+H('MaxEnergy')+'))','(* _u 22.0)')}
  {ctext('"SPARK ENERGY"',WH,'(- _sy (* _u 106.0))',1.2)}
  ; Health bar
  {rect(DK,'(- _cx (* _u 184.0))','(- _sy (* _u 146.0))','(* _u 368.0)','(* _u 30.0)')}
  {rect(col(1,.25,.22),'(- _cx (* _u 180.0))','(- _sy (* _u 142.0))','(* _u 3.6 (`KismetMathLibrary.FMax` 0.0 '+H('Health')+'))','(* _u 22.0)')}
  {ctext('"HEALTH"',WH,'(- _sy (* _u 178.0))',1.2)}
  ; Field journal
  {rect(DK,'(* _u 26.0)','(* _u 26.0)','(* _u 330.0)','(* _u 236.0)')}
  {text('"FIELD JOURNAL"',CY,'(* _u 44.0)','(* _u 40.0)',1.8)}
{rows}  {text('"WASD move   Shift sprint   Space jump   LMB shoot   RMB aim   V view   P menu"',col(1,1,1,.8),'(* _u 30.0)','(- _sy (* _u 44.0))',1.2)}
  ; Banner
  (if (> {H('BannerTime')} 0.0)
    {rect(DK,'(- _cx (* _u 420.0))','(* _u 150.0)','(* _u 840.0)','(* _u 116.0)')}
    {ctext(H('Banner'),GO,'(* _u 162.0)',2.8)}
    {ctext(H('BannerSub'),WH,'(* _u 220.0)',1.6)})
  ; Capture bars
  (bind _all (`GameplayStatics.GetAllActorsOfClass` {cls('BP_Creature')}))
  (for _a _all
    (bind _c (cast {K('BP_Creature')} _a))
    (if (and {C('Companion')} (< {C('Health')} (- (+ 30.0 (* 6.0 (`KismetMathLibrary.Conv_IntToDouble` {C('FollowLevel')}))) 0.5)))
      (bind _q (`self.Project` (+ (`Actor.K2_GetActorLocation` _c) ({MV} 0.0 0.0 90.0)) true))
      (if (> (.z _q) 0.0)
        {rect(DK,'(- (.x _q) (* _u 42.0))','(.y _q)','(* _u 84.0)','(* _u 12.0)')}
        {rect(col(.35,1,.45),'(- (.x _q) (* _u 40.0))','(+ (.y _q) (* _u 2.0))','(* _u 80.0 (/ '+C('Health')+f' (+ 30.0 (* 6.0 (`KismetMathLibrary.Conv_IntToDouble` {C('FollowLevel')})))))','(* _u 8.0)')}))
    (if (and (> {C('Capture')} 0.0) (not {C('Caught')}))
      (bind _p (`self.Project` (+ (`Actor.K2_GetActorLocation` _c) ({MV} 0.0 0.0 170.0)) true))
      (if (> (.z _p) 0.0)
        {rect(DK,'(- (.x _p) (* _u 64.0))','(.y _p)','(* _u 128.0)','(* _u 16.0)')}
        {rect(GO,'(- (.x _p) (* _u 61.0))','(+ (.y _p) (* _u 3.0))','(* _u 122.0 (`KismetMathLibrary.FMin` 1.0 (/ '+C('Capture')+' '+C('CaptureNeeded')+')))','(* _u 10.0)')}
        {text('(`KismetStringLibrary.Concat_StrStr` (`KismetStringLibrary.Concat_StrStr` '+C('SpeciesName')+' "  Lv ") (`KismetStringLibrary.Conv_IntToString` (+ '+C('WildUps')+' 1)))',WH,'(- (.x _p) (* _u 60.0))','(- (.y _p) (* _u 28.0))',1.4)}))))
'''
D['WBP_WildsparkMenu']=f'''
(event `self.Construct`
  (bind (_h _ok) (cast {K('BP_Hunter')} (`GameplayStatics.GetPlayerPawn` 0) :!pure true))
  (if _ok
    (`Slider.SetValue` :`self` (`self.VolumeSlider`) ({P('BP_Hunter','Volume')} _h))
    (`Slider.SetValue` :`self` (`self.SensitivitySlider`) ({P('BP_Hunter','Sensitivity')} _h))
    (`TextBlock.SetText` :`self` (`self.VolumeLabel`) (`KismetTextLibrary.Conv_StringToText` (`KismetStringLibrary.Concat_StrStr` "Volume   " (`KismetStringLibrary.Concat_StrStr` (`KismetStringLibrary.Conv_IntToString` (`KismetMathLibrary.Round` (* 100.0 ({P('BP_Hunter','Volume')} _h)))) "%"))))
    (`TextBlock.SetText` :`self` (`self.SensitivityLabel`) (`KismetTextLibrary.Conv_StringToText` (`KismetStringLibrary.Concat_StrStr` "Mouse sensitivity   " (`KismetStringLibrary.Concat_StrStr` (`KismetStringLibrary.Conv_IntToString` (`KismetMathLibrary.Round` (* 100.0 ({P('BP_Hunter','Sensitivity')} _h)))) "%"))))
    (if (not (`GameplayStatics.DoesSaveGameExist` "Wildspark" 0))
      (`self.SetVisibility` "Collapsed" :`self` (`self.ResetButton`)))
    (if ({P('BP_Hunter','Started')} _h)
      (`TextBlock.SetText` :`self` (`self.PlayButtonText`) (`KismetTextLibrary.Conv_StringToText` "RESUME"))
      (`TextBlock.SetText` :`self` (`self.Subtitle`) (`KismetTextLibrary.Conv_StringToText` "Paused"))
      (elif (> ({P('BP_Hunter','Kinds')} _h) 0)
        (`TextBlock.SetText` :`self` (`self.PlayButtonText`) (`KismetTextLibrary.Conv_StringToText` "CONTINUE"))))))
(event `self.PlayButton.OnClicked`
  (bind (_h _ok) (cast {K('BP_Hunter')} (`GameplayStatics.GetPlayerPawn` 0) :!pure true))
  (if _ok
    ({P('BP_Hunter','CloseMenu')} :`self` _h)))
(event `self.ResetButton.OnClicked`
  (if (`self.ResetArmed`)
    (bind (_h _ok) (cast {K('BP_Hunter')} (`GameplayStatics.GetPlayerPawn` 0) :!pure true))
    (if _ok
      ({P('BP_Hunter','StartOver')} :`self` _h))
    (else
      (set `self.ResetArmed` true)
      (`TextBlock.SetText` :`self` (`self.ResetButtonText`) (`KismetTextLibrary.Conv_StringToText` "ERASE EVERYTHING? CLICK AGAIN")))))
(event `self.QuitButton.OnClicked`
  (bind (_h _ok) (cast {K('BP_Hunter')} (`GameplayStatics.GetPlayerPawn` 0) :!pure true))
  (if _ok
    ({P('BP_Hunter','SaveSettings')} :`self` _h))
  ; The player goes away a frame before the world does, so freeze everything first
  (for _a (`GameplayStatics.GetAllActorsOfClass` "/Script/Engine.Actor")
    (`Actor.SetActorTickEnabled` false :`self` _a))
  (`KismetSystemLibrary.QuitGame` (`GameplayStatics.GetPlayerController` 0)))
(event `self.VolumeSlider.OnValueChanged`
  (params (Value))
  (bind (_h _ok) (cast {K('BP_Hunter')} (`GameplayStatics.GetPlayerPawn` 0) :!pure true))
  (if _ok
    (set {P('BP_Hunter','Volume')} _h Value)
    (`TextBlock.SetText` :`self` (`self.VolumeLabel`) (`KismetTextLibrary.Conv_StringToText` (`KismetStringLibrary.Concat_StrStr` "Volume   " (`KismetStringLibrary.Concat_StrStr` (`KismetStringLibrary.Conv_IntToString` (`KismetMathLibrary.Round` (* 100.0 Value))) "%"))))
    ({P('BP_Hunter','ApplySettings')} :`self` _h)))
(event `self.SensitivitySlider.OnValueChanged`
  (params (Value))
  (bind (_h _ok) (cast {K('BP_Hunter')} (`GameplayStatics.GetPlayerPawn` 0) :!pure true))
  (if _ok
    (set {P('BP_Hunter','Sensitivity')} _h Value)
    (`TextBlock.SetText` :`self` (`self.SensitivityLabel`) (`KismetTextLibrary.Conv_StringToText` (`KismetStringLibrary.Concat_StrStr` "Mouse sensitivity   " (`KismetStringLibrary.Concat_StrStr` (`KismetStringLibrary.Conv_IntToString` (`KismetMathLibrary.Round` (* 100.0 Value))) "%"))))))
(event `self.VolumeSlider.OnMouseCaptureEnd`
  ; Preview the new loudness
  (`GameplayStatics.PlaySound2D` {snd('S_Hit')} 0.8))
(fn `OnKeyDown`
  (params (MyGeometry :type "Geometry Structure") (InKeyEvent :type "KeyEvent Structure"))
  (returns (ReturnValue :type "EventReply Structure"))
  (bind _key (`KismetTextLibrary.Conv_TextToString` (`KismetInputLibrary.Key_GetDisplayName` (`KismetInputLibrary.GetKey` InKeyEvent))))
  (bind (_h _ok) (cast {K('BP_Hunter')} (`GameplayStatics.GetPlayerPawn` 0) :!pure true))
  (if (and _ok (or (== _key "P") (== _key "Tab") (== _key "Escape")))
    (if ({P('BP_Hunter','Started')} _h)
      ({P('BP_Hunter','CloseMenu')} :`self` _h)))
  (return (`WidgetBlueprintLibrary.Handled`)))
'''
import re
# Calls on another object name their target pin explicitly, after the positional arguments.
CALL=re.compile(r'\(`(?:(?:SceneComponent|PrimitiveComponent|CameraComponent|PlayerController|Actor)\.(?!FieldOfView)\w+|[^`]*\.(?:RegisterCatch|ReceiveSpark|TakeHit|Wound))` (?=[(_])')
def end(t,i):
    """Index just past the form starting at i."""
    if t[i]!='(':
        while t[i] not in ' )\n': i+=1
        return i
    d=0; q=None
    while True:
        c=t[i]
        if q: q=None if c==q else q
        elif c in '"`': q=c
        elif c=='(': d+=1
        elif c==')':
            d-=1
            if d==0: return i+1
        i+=1
def fix(t):
    p=0
    while (m:=re.search(r'\(`(?:TextBlock\.SetText|Slider\.SetValue)` (?=:`self` )',t[p:])):
        a=p+m.end(); b=end(t,a+len(':`self` ')); e=end(t,p+m.start())-1
        t=t[:a]+t[b:e].lstrip()+' '+t[a:b]+t[e:]
        p=a
    p=0
    while (m:=CALL.search(t,p)):
        a=m.end(); b=end(t,a); e=end(t,m.start())-1
        t=t[:a]+t[b:e].lstrip()+(' ' if t[b:e].strip() else '')+':`self` '+t[a:b]+t[e:]
        p=m.start()+1
    return t
for k,v in D.items():
    open(k+'.dsl','w').write(fix(v).strip()+'\n')
