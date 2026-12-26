// Rule: the total on a statement always equals the sum of its purchases.
// Alloy tries the possible orders of moves and looks for one that breaks the rule.
// "counted" is the purchases the total includes, so no arithmetic is needed.

sig Purchase { var saw: set Purchase }    // what the total included when this purchase read it
var sig Listed in Purchase {}             // on the statement
var sig Counted in Purchase {}            // included in the total
var sig Started in Purchase {}            // has read the total

// The plan: read the total, then save the purchase and the new total
pred read[p: Purchase] {
  p not in Started
  Started' = Started + p
  saw' = saw ++ p->Counted
  Listed' = Listed
  Counted' = Counted
}
pred save[p: Purchase] {
  p in Started - Listed
  Listed' = Listed + p
  Counted' = p.saw + p
  Started' = Started
  saw' = saw
}

// The fixed plan: read and save in one step
pred readAndSave[p: Purchase] {
  p not in Listed
  Listed' = Listed + p
  Counted' = Counted + p
  Started' = Started
  saw' = saw
}
pred nothing { Listed' = Listed and Counted' = Counted and Started' = Started and saw' = saw }

pred start { no Listed and no Counted and no Started and no saw }
pred firstPlan { start and always (nothing or some p: Purchase | read[p] or save[p]) }
pred fixedPlan { start and always (nothing or some p: Purchase | readAndSave[p]) }

check FirstPlanAddsUp { firstPlan implies always Listed = Counted } for 3
check FixedPlanAddsUp { fixedPlan implies always Listed = Counted } for 3
run FixedPlanCanAddTwo { fixedPlan and eventually #Listed = 2 } for 3
