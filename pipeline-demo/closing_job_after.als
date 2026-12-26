// INV-002 (the "never twice" half): a transaction is never on two statements.
// This describes the DESIGN of the closing job. It does not read any real code.
module closing_job_after

sig Txn {}                              // a posted card transaction
sig Statement { var lines: set Txn }    // the transactions printed on it
var sig Started in Statement {}         // statements a job run has opened
var sig Billed in Txn {}                // transactions marked "already billed"
var lone sig Current in Statement {}    // the statement being filled right now

fact Beginning { no lines and no Started and no Billed and no Current }

// Step 1: a run of the job opens a new statement
pred start[s: Statement] {
  no Current and s not in Started
  Current' = s and Started' = Started + s
  lines' = lines and Billed' = Billed
}

// Step 2: copy one unbilled transaction on to the statement
pred addLine[t: Txn] {
  some Current and t not in Billed and t not in Current.lines
  no lines.t                           // THE FIX: nobody has claimed it yet
  lines' = lines + Current->t
  Current' = Current and Started' = Started and Billed' = Billed
}

// Step 3: mark that transaction as billed
pred markBilled[t: Txn] {
  t in Current.lines and t not in Billed
  Billed' = Billed + t
  lines' = lines and Current' = Current and Started' = Started
}

// The job can die at any moment. Saved data stays; the run is lost.
pred crash {
  some Current and no Current'
  lines' = lines and Started' = Started and Billed' = Billed
}

pred nothing { lines' = lines and Current' = Current and Started' = Started and Billed' = Billed }

fact Steps {
  always (nothing or crash or (some s: Statement | start[s])
          or (some t: Txn | addLine[t] or markBilled[t]))
}

// The invariant
assert NeverTwice { always all t: Txn | lone lines.t }

check NeverTwice for 3 but 1..10 steps

// Sanity check: the design can still bill every transaction
run CanStillBillEverything { #Txn = 2 and eventually Txn = Billed } for 3 but 1..10 steps
