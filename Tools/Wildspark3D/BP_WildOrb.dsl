(event `self.ReceiveHit`
  (params (MyComp) (Other) (OtherComp) (bSelfMoved) (HitLocation) (HitNormal) (NormalImpulse) (Hit))
  (`self.K2_DestroyActor`))
(event `self.ReceiveTick`
  (params (DeltaSeconds))
  (if (not (`self.Spent`))
    (bind (_h _okh) (cast `/Game/Wildspark/Blueprints/BP_Hunter.BP_Hunter_C` (`GameplayStatics.GetPlayerPawn` 0) :!pure true))
    (if _okh
      (if (< (`KismetMathLibrary.VSize` (- (`Actor.K2_GetActorLocation` :`self` _h) (`self.K2_GetActorLocation`))) 95.0)
        (set `self.Spent` true)
        (`/Game/Wildspark/Blueprints/BP_Hunter.TakeHit` (`self.Power`) :`self` _h))))
  (bind _all (`GameplayStatics.GetAllActorsOfClass` "/Game/Wildspark/Blueprints/BP_Creature.BP_Creature_C"))
  (for _a _all
    (bind (_o _oko) (cast `/Game/Wildspark/Blueprints/BP_Creature.BP_Creature_C` _a :!pure true))
    (if (and _oko (not (`self.Spent`)))
      (if (and (`/Game/Wildspark/Blueprints/BP_Creature.Companion` _o) (<= (`/Game/Wildspark/Blueprints/BP_Creature.RestTimer` _o) 0.0) (< (`KismetMathLibrary.VSize` (- (`Actor.K2_GetActorLocation` :`self` _o) (`self.K2_GetActorLocation`))) 80.0))
        (set `self.Spent` true)
        (`/Game/Wildspark/Blueprints/BP_Creature.Wound` (`self.Power`) :`self` _o))))
  (if (`self.Spent`)
    (`self.K2_DestroyActor`)))
