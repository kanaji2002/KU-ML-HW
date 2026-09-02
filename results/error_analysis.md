# Error Analysis

Total evaluations: 5000, misclassified: 2444 (48.9%)

## Failure type breakdown

- evidence_not_retrieved: 710
- evidence_retrieved_but_wrong_after_compression: 650
- evidence_retrieved_but_llm_reading_error: 573
- nei_misclassified: 511

## 10 example failures

### id=93565 top_k=1 compression=False (nei_misclassified)
- Claim: Westworld (TV series)'s first season has ten hour-long episodes.
- Gold label: NOT ENOUGH INFO / Prediction: REFUTES
- Gold evidence: (none, NEI)
- Retrieved evidence: ['Ten matches were contested at the event , with no pre-show.\n']
- Context fed to LLM: Ten matches were contested at the event , with no pre-show.


### id=93565 top_k=1 compression=True (nei_misclassified)
- Claim: Westworld (TV series)'s first season has ten hour-long episodes.
- Gold label: NOT ENOUGH INFO / Prediction: REFUTES
- Gold evidence: (none, NEI)
- Retrieved evidence: ['Ten matches were contested at the event , with no pre-show.\n']
- Context fed to LLM: Ten matches contested pre - show

### id=93565 top_k=3 compression=False (nei_misclassified)
- Claim: Westworld (TV series)'s first season has ten hour-long episodes.
- Gold label: NOT ENOUGH INFO / Prediction: REFUTES
- Gold evidence: (none, NEI)
- Retrieved evidence: ['Ten matches were contested at the event , with no pre-show.\n', "Edward Cullen -LRB- né Edward Anthony Masen -RRB- is a fictional character in Stephenie Meyer 's Twilight series.\n", "It has a 32 percent larger landmass than the North Island so is sometimes referred to as the `` mainland '' of New Zealand , especially by South Island residents , but only 23 percent of New Zealand 's million inhabitants live there.\n"]
- Context fed to LLM: Ten matches were contested at the event , with no pre-show.

Edward Cullen -LRB- né Edward Anthony Masen -RRB- is a fictional character in Stephenie Meyer 's Twilight series.

It has a 32 percent larger landmass than the North Island so is sometimes referred to as the `` mainland '' of New Zealand , especially by South Island residents , but only 23 percent of New Zealand 's million inhabitants live there.


### id=93565 top_k=3 compression=True (nei_misclassified)
- Claim: Westworld (TV series)'s first season has ten hour-long episodes.
- Gold label: NOT ENOUGH INFO / Prediction: REFUTES
- Gold evidence: (none, NEI)
- Retrieved evidence: ['Ten matches were contested at the event , with no pre-show.\n', "Edward Cullen -LRB- né Edward Anthony Masen -RRB- is a fictional character in Stephenie Meyer 's Twilight series.\n", "It has a 32 percent larger landmass than the North Island so is sometimes referred to as the `` mainland '' of New Zealand , especially by South Island residents , but only 23 percent of New Zealand 's million inhabitants live there.\n"]
- Context fed to LLM: Ten matches contested no pre - show. Edward Cullen LRB Masen RRB fictional Stephenie Meyer Twilight series 32 percent larger landmass North Island mainland New Zealand 23 percent New million inhabitants live

### id=93565 top_k=5 compression=False (nei_misclassified)
- Claim: Westworld (TV series)'s first season has ten hour-long episodes.
- Gold label: NOT ENOUGH INFO / Prediction: REFUTES
- Gold evidence: (none, NEI)
- Retrieved evidence: ['Ten matches were contested at the event , with no pre-show.\n', "Edward Cullen -LRB- né Edward Anthony Masen -RRB- is a fictional character in Stephenie Meyer 's Twilight series.\n", "It has a 32 percent larger landmass than the North Island so is sometimes referred to as the `` mainland '' of New Zealand , especially by South Island residents , but only 23 percent of New Zealand 's million inhabitants live there.\n", 'Team Fortress 2 -LRB- TF2 -RRB- is a team-based multiplayer first-person shooter video game developed and published by Valve Corporation.\n', 'Camp Flog Gnaw is an annual carnival created and hosted by Tyler , The Creator and Odd Future.\nCamp Flog Gnaw has been held every year since 2012.\n']
- Context fed to LLM: Ten matches were contested at the event , with no pre-show.

Edward Cullen -LRB- né Edward Anthony Masen -RRB- is a fictional character in Stephenie Meyer 's Twilight series.

It has a 32 percent larger landmass than the North Island so is sometimes referred to as the `` mainland '' of New Zealand , especially by South Island residents , but only 23 percent of New Zealand 's million inhabitants live there.

Team Fortress 2 -LRB- TF2 -RRB- is a team-based multiplayer first-person shooter video game developed and published by Valve Corporation.

Camp Flog Gnaw is an annual carnival created and hosted by Tyler , The Creator and Odd Future.
Camp Flog Gnaw has been held every year since 2012.


### id=93565 top_k=5 compression=True (nei_misclassified)
- Claim: Westworld (TV series)'s first season has ten hour-long episodes.
- Gold label: NOT ENOUGH INFO / Prediction: REFUTES
- Gold evidence: (none, NEI)
- Retrieved evidence: ['Ten matches were contested at the event , with no pre-show.\n', "Edward Cullen -LRB- né Edward Anthony Masen -RRB- is a fictional character in Stephenie Meyer 's Twilight series.\n", "It has a 32 percent larger landmass than the North Island so is sometimes referred to as the `` mainland '' of New Zealand , especially by South Island residents , but only 23 percent of New Zealand 's million inhabitants live there.\n", 'Team Fortress 2 -LRB- TF2 -RRB- is a team-based multiplayer first-person shooter video game developed and published by Valve Corporation.\n', 'Camp Flog Gnaw is an annual carnival created and hosted by Tyler , The Creator and Odd Future.\nCamp Flog Gnaw has been held every year since 2012.\n']
- Context fed to LLM: Ten matches contested no pre - show. Edward Cullen LRB Masen RRB character Stephenie Meyer Twilight series 32 percent larger landmass North Island mainland New Zealand 23 percent million inhabitants live. Team Fortress 2 team multiplayer first shooter game Valve Corporation. Camp Flog Gnaw annual carnival Tyler The Creator Odd Future. Gnaw held since 2012

### id=93565 top_k=10 compression=False (nei_misclassified)
- Claim: Westworld (TV series)'s first season has ten hour-long episodes.
- Gold label: NOT ENOUGH INFO / Prediction: REFUTES
- Gold evidence: (none, NEI)
- Retrieved evidence: ['Ten matches were contested at the event , with no pre-show.\n', "Edward Cullen -LRB- né Edward Anthony Masen -RRB- is a fictional character in Stephenie Meyer 's Twilight series.\n", "It has a 32 percent larger landmass than the North Island so is sometimes referred to as the `` mainland '' of New Zealand , especially by South Island residents , but only 23 percent of New Zealand 's million inhabitants live there.\n", 'Team Fortress 2 -LRB- TF2 -RRB- is a team-based multiplayer first-person shooter video game developed and published by Valve Corporation.\n', 'Camp Flog Gnaw is an annual carnival created and hosted by Tyler , The Creator and Odd Future.\nCamp Flog Gnaw has been held every year since 2012.\n', 'He has received several awards and recognition for his work , including the National Film Award for Best Director for his fourth feature film Naan Kadavul -LRB- 2009 -RRB-.\n', 'The Pakistan Movement was the result of a series of social , political , and intellectual transformations in Pakistani society , government , and ways of thinking.\n', 'Norton has been immortalized as the basis of characters in the literature of writers Mark Twain , Robert Louis Stevenson , Christopher Moore , Morris and Goscinny , Selma Lagerlöf , and Neil Gaiman.\n', 'Bush , who grew up in Houston , is the second son of former President George H. W. Bush and former First Lady Barbara Bush , and a younger brother of former President George W. Bush.\n', 'Bush , who grew up in Houston , is the second son of former President George H. W. Bush and former First Lady Barbara Bush , and a younger brother of former President George W. Bush.\n']
- Context fed to LLM: Ten matches were contested at the event , with no pre-show.

Edward Cullen -LRB- né Edward Anthony Masen -RRB- is a fictional character in Stephenie Meyer 's Twilight series.

It has a 32 percent larger landmass than the North Island so is sometimes referred to as the `` mainland '' of New Zealand , especially by South Island residents , but only 23 percent of New Zealand 's million inhabitants live there.

Team Fortress 2 -LRB- TF2 -RRB- is a team-based multiplayer first-person shooter video game developed and published by Valve Corporation.

Camp Flog Gnaw is an annual carnival created and hosted by Tyler , The Creator and Odd Future.
Camp Flog Gnaw has been held every year since 2012.

He has received several awards and recognition for his work , including the National Film Award for Best Director for his fourth feature film Naan Kadavul -LRB- 2009 -RRB-.

The Pakistan Movement was the result of a series of social , political , and intellectual transformations in Pakistani society , government , and ways of thinking.

Norton has been immortalized as the basis of characters in the literature of writers Mark Twain , Robert Louis Stevenson , Christopher Moore , Morris and Goscinny , Selma Lagerlöf , and Neil Gaiman.

Bush , who grew up in Houston , is the second son of former President George H. W. Bush and former First Lady Barbara Bush , and a younger brother of former President George W. Bush.

Bush , who grew up in Houston , is the second son of former President George H. W. Bush and former First Lady Barbara Bush , and a younger brother of former President George W. Bush.


### id=194234 top_k=1 compression=False (nei_misclassified)
- Claim: Mike Friedrich is from America.
- Gold label: NOT ENOUGH INFO / Prediction: REFUTES
- Gold evidence: (none, NEI)
- Retrieved evidence: ['His crimes , committed around his hometown of Plainfield , Wisconsin , gathered widespread notoriety after authorities discovered that Gein had exhumed corpses from local graveyards and fashioned trophies and keepsakes from their bones and skin.\n']
- Context fed to LLM: His crimes , committed around his hometown of Plainfield , Wisconsin , gathered widespread notoriety after authorities discovered that Gein had exhumed corpses from local graveyards and fashioned trophies and keepsakes from their bones and skin.


### id=194234 top_k=1 compression=True (nei_misclassified)
- Claim: Mike Friedrich is from America.
- Gold label: NOT ENOUGH INFO / Prediction: REFUTES
- Gold evidence: (none, NEI)
- Retrieved evidence: ['His crimes , committed around his hometown of Plainfield , Wisconsin , gathered widespread notoriety after authorities discovered that Gein had exhumed corpses from local graveyards and fashioned trophies and keepsakes from their bones and skin.\n']
- Context fed to LLM: crimes committed Plainfield Wisconsin gathered notoriety Gein exhumed corpses fashioned trophies keepsakes

### id=194234 top_k=3 compression=False (nei_misclassified)
- Claim: Mike Friedrich is from America.
- Gold label: NOT ENOUGH INFO / Prediction: REFUTES
- Gold evidence: (none, NEI)
- Retrieved evidence: ['His crimes , committed around his hometown of Plainfield , Wisconsin , gathered widespread notoriety after authorities discovered that Gein had exhumed corpses from local graveyards and fashioned trophies and keepsakes from their bones and skin.\n', 'From west to east they are , in order Aruba , Curaçao , and Bonaire.\n', 'Spider-Man 2 is a 2004 American superhero film directed by Sam Raimi and written by Alvin Sargent from a story by Alfred Gough , Miles Millar , and Michael Chabon.\n']
- Context fed to LLM: His crimes , committed around his hometown of Plainfield , Wisconsin , gathered widespread notoriety after authorities discovered that Gein had exhumed corpses from local graveyards and fashioned trophies and keepsakes from their bones and skin.

From west to east they are , in order Aruba , Curaçao , and Bonaire.

Spider-Man 2 is a 2004 American superhero film directed by Sam Raimi and written by Alvin Sargent from a story by Alfred Gough , Miles Millar , and Michael Chabon.

