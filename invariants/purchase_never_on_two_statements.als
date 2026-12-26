// Rule: a purchase is never on two statements.
// Alloy tries the possible orders of moves and looks for one that breaks the rule.

// The pieces
sig Purchase {}
sig Statement { var purchases: set Purchase }

// The moves
pred add[s: Statement, p: Purchase] {
  no purchases.p                       // it is on no statement yet. Delete this line to see Alloy find a bad story
  purchases' = purchases + s->p
}
pred remove[s: Statement, p: Purchase] {
  p in s.purchases
  purchases' = purchases - s->p
}
pred nothing { purchases' = purchases }

// The game: start empty, then make one move at a time
fact {
  no purchases
  always (nothing or some s: Statement, p: Purchase | add[s, p] or remove[s, p])
}

// What must never happen
check NeverOnTwoStatements { always all p: Purchase | lone purchases.p } for 3
