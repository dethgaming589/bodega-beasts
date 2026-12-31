(event `self.ReceiveHit`
  (params (MyComp) (Other) (OtherComp) (bSelfMoved) (HitLocation) (HitNormal) (NormalImpulse) (Hit))
  (bind (_critter _iscritter) (cast `/Game/Wildspark/Blueprints/BP_Creature.BP_Creature_C` Other :!pure true))
  (if _iscritter
    (`/Game/Wildspark/Blueprints/BP_Creature.ReceiveSpark` (`self.Power`) :`self` _critter)
    (bind (_h _ish) (cast `/Game/Wildspark/Blueprints/BP_Hunter.BP_Hunter_C` (`GameplayStatics.GetPlayerPawn` 0) :!pure true))
    (if _ish
      (set `/Game/Wildspark/Blueprints/BP_Hunter.HitFlash` _h 1.0)))
  (`self.K2_DestroyActor`))
