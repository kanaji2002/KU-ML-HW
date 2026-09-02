# Error Analysis

Total evaluations: 5000, misclassified: 3314 (66.3%)

## Failure type breakdown

- nei_misclassified: 1330
- evidence_not_retrieved: 702
- evidence_retrieved_but_llm_reading_error: 641
- evidence_retrieved_but_wrong_after_compression: 641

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


### id=93565 top_k=10 compression=True (nei_misclassified)
- Claim: Westworld (TV series)'s first season has ten hour-long episodes.
- Gold label: NOT ENOUGH INFO / Prediction: REFUTES
- Gold evidence: (none, NEI)
- Retrieved evidence: ['Ten matches were contested at the event , with no pre-show.\n', "Edward Cullen -LRB- né Edward Anthony Masen -RRB- is a fictional character in Stephenie Meyer 's Twilight series.\n", "It has a 32 percent larger landmass than the North Island so is sometimes referred to as the `` mainland '' of New Zealand , especially by South Island residents , but only 23 percent of New Zealand 's million inhabitants live there.\n", 'Team Fortress 2 -LRB- TF2 -RRB- is a team-based multiplayer first-person shooter video game developed and published by Valve Corporation.\n', 'Camp Flog Gnaw is an annual carnival created and hosted by Tyler , The Creator and Odd Future.\nCamp Flog Gnaw has been held every year since 2012.\n', 'He has received several awards and recognition for his work , including the National Film Award for Best Director for his fourth feature film Naan Kadavul -LRB- 2009 -RRB-.\n', 'The Pakistan Movement was the result of a series of social , political , and intellectual transformations in Pakistani society , government , and ways of thinking.\n', 'Norton has been immortalized as the basis of characters in the literature of writers Mark Twain , Robert Louis Stevenson , Christopher Moore , Morris and Goscinny , Selma Lagerlöf , and Neil Gaiman.\n', 'Bush , who grew up in Houston , is the second son of former President George H. W. Bush and former First Lady Barbara Bush , and a younger brother of former President George W. Bush.\n', 'Bush , who grew up in Houston , is the second son of former President George H. W. Bush and former First Lady Barbara Bush , and a younger brother of former President George W. Bush.\n']
- Context fed to LLM: Ten matches contested no pre - show Edward Cullen LRB Masen - RRB fictional character Stephenie Meyer ' s Twilight series 32 percent larger landmass North Island mainland New Zealand 23 percent New Zealand million inhabitants live Team Fortress 2 - LRB team - based multiplayer first - person shooter video game Valve Corporation Camp Flog Gnaw annual carnival by Tyler The Creator Odd Future held since 2012. received awards National Film Award Best Director fourth film Naan Kadavul - LRB - 2009 - RRB Pakistan Movement social political intellectual transformations Pakistani society government Norton basis Mark Twain Robert Louis Stevenson Christopher Moore Morris Goscinny Selma Lagerlöf Neil Gaiman Bush Houston second son of former President George H. W. Bush First Lady Barbara Bush younger brother son younger brother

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
