globalThis.clinicSpokenScenes = [
  {
    anchors: { Dino: [27, 20], Bird: [74, 23] },
    lines: [
      ["Narrator", "Bird finds Dino’s paper file using his medical record (MR) number.", "Bird finds Dino's paper file using his medical record number."],
      ["Bird", "Your address?"],
      ["Dino", "12 Fern Lane.", "Twelve Fern Lane."],
      ["Narrator", "You’re the clinic’s improvement lead. Watch what happens at both desks.", "You’re the clinic’s improvement leed. Watch what happens at both desks."],
    ],
  },
  {
    anchors: { Nurse: [80, 24], Dino: [15, 37] },
    lines: [
      ["Narrator", "Nurse opens a separate paper form."],
      ["Nurse", "Your address?"],
      ["Dino", "Why am I giving my details again? I just gave them at reception."],
    ],
  },
  {
    lines: [
      ["Narrator", "Look at the two forms. The same address, 12 Fern Lane, appears on both.", "Look at the two forms. The same address, Twelve Fern Lane, appears on both."],
      ["Narrator", "Which step adds duplicate work?", null, "prompt"],
    ],
  },
  {
    anchors: { Nurse: [83, 28] },
    lines: [
      ["Narrator", "You suggest a shared electronic health record (EHR). Bird enters the address once.", "You suggest a shared electronic health record. Bird enters the address once."],
      ["Nurse", "I’ll find your record by MR number, confirm your identity and check your saved address.", "I'll find your record by M R number, confirm your identity and check your saved address."],
      ["Narrator", "Which plan sets up a trial the clinic can evaluate?", null, "prompt"],
    ],
  },
  {
    anchors: { Bird: [25, 28], Nurse: [73, 19] },
    lines: [
      ["Bird", "I’ll organise Tuesday morning’s trial."],
      ["Nurse", "I’ll compare time per patient and address errors with Monday’s paper process."],
    ],
  },
  {
    lines: [
      ["Narrator", "Lean helped you spot duplicate work."],
      ["Narrator", "EHR lets both desks use the same record.", "E H R lets both desks use the same record."],
      ["Narrator", "Project management gave the trial an owner, a date and measures to compare."],
    ],
  },
];
