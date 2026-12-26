// statement/billed-once, checked on the DESIGN of the closing job.
// This file does not read the Python code.
module billed_once
open util/ordering[Month]

enum Design { StatementThenTick, TickThenStatement, Final }
one sig Job { design: Design }                 // which version we are checking

sig Purchase { var posted: lone Month }        // the month it was posted in, once bought
sig Month { var lines: set Purchase }          // the purchases on that month's statement
var one sig Today in Month {}
var sig Issued in Month {}                     // months that have a statement
var sig Ticked in Purchase {}                  // purchases marked "billed"
var lone sig Closing in Month {}               // the job is between its two writes
var sig InHand in Purchase {}                  // the purchases the running job has read

fact Beginning {
  Today = first
  no posted and no lines and no Issued and no Ticked and no Closing and no InHand
}

fun waiting[m: Month]: set Purchase { { p: Purchase - Ticked | some p.posted and lte[p.posted, m] } }

// ---- What can happen ----

pred buy[p: Purchase] {
  no p.posted
  posted' = posted + p->Today                  // purchase/never-backdated
  Today' = Today and saved_unchanged and job_unchanged
}

pred monthEnds {
  some next[Today] and Today' = next[Today]
  posted' = posted and saved_unchanged and job_unchanged
}

// The job reads what is waiting and makes its first write
pred firstWrite[m: Month] {
  no Closing and lt[m, Today]                  // statement/only-finished-months
  Closing' = m and InHand' = waiting[m]
  Job.design = TickThenStatement
    implies (tick[waiting[m]] and statements_unchanged)
    else (saveStatement[m, waiting[m]] and Ticked' = Ticked)
  Today' = Today and posted' = posted
}

pred secondWrite {
  some Closing and no Closing' and no InHand'
  Job.design = TickThenStatement
    implies (saveStatement[Closing, InHand] and Ticked' = Ticked)
    else (tick[InHand] and statements_unchanged)
  Today' = Today and posted' = posted
}

// The job dies between the two writes. What was saved stays.
pred crash {
  some Closing and no Closing' and no InHand'
  Today' = Today and posted' = posted and saved_unchanged
}

pred nothing { Today' = Today and posted' = posted and saved_unchanged and job_unchanged }

fact Steps {
  always (nothing or monthEnds or secondWrite or crash
          or (some p: Purchase | buy[p]) or (some m: Month | firstWrite[m]))
}

// ---- The two writes ----

pred saveStatement[m: Month, ps: set Purchase] {
  m in Issued
    implies statements_unchanged               // this month already has a statement
    else {
      Issued' = Issued + m
      Job.design = Final
        implies lines' = lines + m->(ps - Month.lines)   // THE FIX: skip what is on one already
        else lines' = lines + m->ps
    }
}

pred tick[ps: set Purchase] {
  Job.design = Final
    implies Ticked' = Ticked + (ps & Month.lines)        // THE FIX: tick only what is on one
    else Ticked' = Ticked + ps
}

pred statements_unchanged { lines' = lines and Issued' = Issued }
pred saved_unchanged { statements_unchanged and Ticked' = Ticked }
pred job_unchanged { Closing' = Closing and InHand' = InHand }

// ---- The rule, in two halves ----

pred neverTwice  { always all p: Purchase | lone lines.p }
pred neverMissed { always all m: Issued, p: Purchase |
                     (some p.posted and lte[p.posted, m]) implies some lines.p }

// SAT means Alloy found a bad story. UNSAT means it found none within these limits.
check StatementThenTick_NeverTwice  { Job.design = StatementThenTick implies neverTwice }  for 3 but 1..10 steps
check StatementThenTick_NeverMissed { Job.design = StatementThenTick implies neverMissed } for 3 but 1..10 steps
check TickThenStatement_NeverTwice  { Job.design = TickThenStatement implies neverTwice }  for 3 but 1..10 steps
check TickThenStatement_NeverMissed { Job.design = TickThenStatement implies neverMissed } for 3 but 1..10 steps
check Final_NeverTwice              { Job.design = Final implies neverTwice }              for 3 but 1..10 steps
check Final_NeverMissed             { Job.design = Final implies neverMissed }             for 3 but 1..10 steps

// Is the final job still useful? It can crash and still bill and tick everything.
run Final_StillBillsEverything {
  Job.design = Final and #Purchase = 2 and eventually crash
  eventually (Purchase = Month.lines and Purchase = Ticked)
} for 3 but 1..10 steps
