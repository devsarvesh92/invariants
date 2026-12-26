// INV-001: every purchase is on exactly one statement.
// This describes the DESIGN of the closing job. It does not read the Python code.
module INV_001

enum Design { Before, After }
one sig Service { design: Design }             // which version we are checking

sig Purchase {}
sig Statement { var lists: set Purchase }      // the purchases printed on it
var sig Billed in Purchase {}                  // purchases with a tick mark
var lone sig InHand in Purchase {}             // on a statement, tick not written yet

fact Beginning { no lists and no Billed and no InHand }

// The job takes a purchase with no tick mark and puts it on a statement
pred putOnStatement[p: Purchase, s: Statement] {
  no InHand and p not in Billed
  (Service.design = After and some lists.p)
    implies lists' = lists                     // THE FIX: already on a statement, add nothing
    else lists' = lists + s->p
  InHand' = p and Billed' = Billed
}

pred tick {
  some InHand
  Billed' = Billed + InHand
  no InHand' and lists' = lists
}

// The job can die between the two writes. What was saved stays.
pred crash {
  some InHand and no InHand'
  lists' = lists and Billed' = Billed
}

pred nothing { lists' = lists and Billed' = Billed and InHand' = InHand }

fact Steps {
  always (nothing or crash or tick or (some p: Purchase, s: Statement | putOnStatement[p, s]))
}

// The rule: never on two statements, and a ticked purchase really is on one
pred rule {
  always ((all p: Purchase | lone lists.p) and (all p: Billed | one lists.p))
}

check BeforeFix { Service.design = Before implies rule } for 3 but 1..10 steps
check AfterFix  { Service.design = After  implies rule } for 3 but 1..10 steps

// Is the fixed job still useful? It can crash and still bill everything.
run StillBillsEverything {
  Service.design = After and #Purchase = 2 and eventually crash and eventually Billed = Purchase
} for 3 but 1..10 steps
