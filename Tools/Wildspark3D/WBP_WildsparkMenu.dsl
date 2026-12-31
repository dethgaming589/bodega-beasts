(event `self.Construct`
  (bind (_h _ok) (cast `/Game/Wildspark/Blueprints/BP_Hunter.BP_Hunter_C` (`GameplayStatics.GetPlayerPawn` 0) :!pure true))
  (if _ok
    (`Slider.SetValue` (`/Game/Wildspark/Blueprints/BP_Hunter.Volume` _h) :`self` (`self.VolumeSlider`))
    (`Slider.SetValue` (`/Game/Wildspark/Blueprints/BP_Hunter.Sensitivity` _h) :`self` (`self.SensitivitySlider`))
    (`TextBlock.SetText` (`KismetTextLibrary.Conv_StringToText` (`KismetStringLibrary.Concat_StrStr` "Volume   " (`KismetStringLibrary.Concat_StrStr` (`KismetStringLibrary.Conv_IntToString` (`KismetMathLibrary.Round` (* 100.0 (`/Game/Wildspark/Blueprints/BP_Hunter.Volume` _h)))) "%"))) :`self` (`self.VolumeLabel`))
    (`TextBlock.SetText` (`KismetTextLibrary.Conv_StringToText` (`KismetStringLibrary.Concat_StrStr` "Mouse sensitivity   " (`KismetStringLibrary.Concat_StrStr` (`KismetStringLibrary.Conv_IntToString` (`KismetMathLibrary.Round` (* 100.0 (`/Game/Wildspark/Blueprints/BP_Hunter.Sensitivity` _h)))) "%"))) :`self` (`self.SensitivityLabel`))
    (if (not (`GameplayStatics.DoesSaveGameExist` "Wildspark" 0))
      (`self.SetVisibility` "Collapsed" :`self` (`self.ResetButton`)))
    (if (`/Game/Wildspark/Blueprints/BP_Hunter.Started` _h)
      (`TextBlock.SetText` (`KismetTextLibrary.Conv_StringToText` "RESUME") :`self` (`self.PlayButtonText`))
      (`TextBlock.SetText` (`KismetTextLibrary.Conv_StringToText` "Paused") :`self` (`self.Subtitle`))
      (elif (> (`/Game/Wildspark/Blueprints/BP_Hunter.Kinds` _h) 0)
        (`TextBlock.SetText` (`KismetTextLibrary.Conv_StringToText` "CONTINUE") :`self` (`self.PlayButtonText`))))))
(event `self.PlayButton.OnClicked`
  (bind (_h _ok) (cast `/Game/Wildspark/Blueprints/BP_Hunter.BP_Hunter_C` (`GameplayStatics.GetPlayerPawn` 0) :!pure true))
  (if _ok
    (`/Game/Wildspark/Blueprints/BP_Hunter.CloseMenu` :`self` _h)))
(event `self.ResetButton.OnClicked`
  (if (`self.ResetArmed`)
    (bind (_h _ok) (cast `/Game/Wildspark/Blueprints/BP_Hunter.BP_Hunter_C` (`GameplayStatics.GetPlayerPawn` 0) :!pure true))
    (if _ok
      (`/Game/Wildspark/Blueprints/BP_Hunter.StartOver` :`self` _h))
    (else
      (set `self.ResetArmed` true)
      (`TextBlock.SetText` (`KismetTextLibrary.Conv_StringToText` "ERASE EVERYTHING? CLICK AGAIN") :`self` (`self.ResetButtonText`)))))
(event `self.QuitButton.OnClicked`
  (bind (_h _ok) (cast `/Game/Wildspark/Blueprints/BP_Hunter.BP_Hunter_C` (`GameplayStatics.GetPlayerPawn` 0) :!pure true))
  (if _ok
    (`/Game/Wildspark/Blueprints/BP_Hunter.SaveSettings` :`self` _h))
  ; The player goes away a frame before the world does, so freeze everything first
  (for _a (`GameplayStatics.GetAllActorsOfClass` "/Script/Engine.Actor")
    (`Actor.SetActorTickEnabled` false :`self` _a))
  (`KismetSystemLibrary.QuitGame` (`GameplayStatics.GetPlayerController` 0)))
(event `self.VolumeSlider.OnValueChanged`
  (params (Value))
  (bind (_h _ok) (cast `/Game/Wildspark/Blueprints/BP_Hunter.BP_Hunter_C` (`GameplayStatics.GetPlayerPawn` 0) :!pure true))
  (if _ok
    (set `/Game/Wildspark/Blueprints/BP_Hunter.Volume` _h Value)
    (`TextBlock.SetText` (`KismetTextLibrary.Conv_StringToText` (`KismetStringLibrary.Concat_StrStr` "Volume   " (`KismetStringLibrary.Concat_StrStr` (`KismetStringLibrary.Conv_IntToString` (`KismetMathLibrary.Round` (* 100.0 Value))) "%"))) :`self` (`self.VolumeLabel`))
    (`/Game/Wildspark/Blueprints/BP_Hunter.ApplySettings` :`self` _h)))
(event `self.SensitivitySlider.OnValueChanged`
  (params (Value))
  (bind (_h _ok) (cast `/Game/Wildspark/Blueprints/BP_Hunter.BP_Hunter_C` (`GameplayStatics.GetPlayerPawn` 0) :!pure true))
  (if _ok
    (set `/Game/Wildspark/Blueprints/BP_Hunter.Sensitivity` _h Value)
    (`TextBlock.SetText` (`KismetTextLibrary.Conv_StringToText` (`KismetStringLibrary.Concat_StrStr` "Mouse sensitivity   " (`KismetStringLibrary.Concat_StrStr` (`KismetStringLibrary.Conv_IntToString` (`KismetMathLibrary.Round` (* 100.0 Value))) "%"))) :`self` (`self.SensitivityLabel`))))
(event `self.VolumeSlider.OnMouseCaptureEnd`
  ; Preview the new loudness
  (`GameplayStatics.PlaySound2D` "/Game/Wildspark/Audio/S_Hit.S_Hit" 0.8))
(fn `OnKeyDown`
  (params (MyGeometry :type "Geometry Structure") (InKeyEvent :type "KeyEvent Structure"))
  (returns (ReturnValue :type "EventReply Structure"))
  (bind _key (`KismetTextLibrary.Conv_TextToString` (`KismetInputLibrary.Key_GetDisplayName` (`KismetInputLibrary.GetKey` InKeyEvent))))
  (bind (_h _ok) (cast `/Game/Wildspark/Blueprints/BP_Hunter.BP_Hunter_C` (`GameplayStatics.GetPlayerPawn` 0) :!pure true))
  (if (and _ok (or (== _key "P") (== _key "Tab") (== _key "Escape")))
    (if (`/Game/Wildspark/Blueprints/BP_Hunter.Started` _h)
      (`/Game/Wildspark/Blueprints/BP_Hunter.CloseMenu` :`self` _h)))
  (return (`WidgetBlueprintLibrary.Handled`)))
