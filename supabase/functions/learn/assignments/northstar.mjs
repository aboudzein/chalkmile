import { room, draft, pages, pilot, rollout, queryVector } from './facts.mjs'

const scoreSummary = pages
  .map(
    ({ id, score, claim }, i) =>
      `${['First', 'Second', 'Third'][i]} result ${id} · match score ${score.toFixed(2)} · ${claim}.`,
  )
  .join(' ')
const deskSummary = pilot.desks.map(
  ({ name, correct, wrong, referred }) =>
    `${name} · ${correct} correct direct answers, ${wrong} wrong direct ${wrong === 1 ? 'answer' : 'answers'}, ${referred} sent for review.`,
)

// This is fictional. Each episode only reveals what the team knows at that point.
export const northstar = {
  id: 'northstar-last-bus',
  version: 1,
  company: 'Northstar',
  title: 'The Last Bus',
  role: 'Product engineer',
  intro:
    'You’re Evan, the engineer on call. Your team built Northstar’s search tool. Help Maya answer Nadia, then find out why the AI said yes.',
  people: {
    maya: {
      name: 'Maya Chen',
      title: 'Caseworker',
      quote: '“She’s still on the line. What can I tell her for sure?”',
      greeting: 'She’s still on the line. What can I tell her for sure?',
    },
    nadia: {
      name: 'Nadia Rahal',
      title: 'Mother of two',
      quote: '“Before I wake her up… are they expecting us?”',
      greeting:
        'Sami’s been awake since five. I can carry Noor, but I can’t take them to three more doors. Are they expecting us?',
    },
    lea: {
      name: 'Lea Silva',
      title: 'Dispatcher',
      quote: '“I’ve got the driver on the radio. What do you need me to ask?”',
      greeting: 'I can speak to the driver. What do you need to know about this bus?',
    },
    mark: {
      name: 'Mark Bennett',
      title: 'Night supervisor',
      quote: '“I can reach the person who put the room on hold.”',
      greeting: 'I’m looking at the night desk log. What would you like me to verify?',
    },
  },
  scenes: [
    {
      id: 'brief',
      episode: {
        pay: 200,
        title: 'Still on the line',
        goal: 'Answer Maya as Evan. Decide what to investigate about the AI’s reply.',
        achievement: 'A promise Maya can keep',
      },
      author: 'maya',
      when: room.now + ' · North Pier',
      subject: 'Should Nadia wake her daughter?',
      body: [
        'Five nights since the flood. Nadia’s at North Pier with both kids and the last bus is here. Before she wakes Noor, she wants to know if Harbor House is expecting all three of them.',
        'I almost hit Send. Yesterday I forwarded what the same AI found for her. Three beds, three different buildings.',
        'Evan, you’re the engineer on call. What can I tell Nadia right now? Then I need you to find out why our AI said yes. Line two’s already ringing.',
      ],
      files: [
        {
          id: 'listing',
          title: 'Harbor House room list',
          kind: 'Availability board',
          lines: [
            room.listed + ' · Shift snapshot',
            room.site + ' · Room ' + room.number,
            'One family room · Sleeps ' + room.beds,
            'Available',
            'The list shows capacity when staff took the snapshot. It has no field for a case or reservation.',
          ],
        },
        {
          id: 'hold',
          title: 'Night desk entry',
          kind: 'Shift log',
          lines: [
            room.held + ' · Signed by the night desk',
            room.site + ' · Room ' + room.number,
            'On hold',
            'Held for · —',
            'No expiry or confirmation number appears in this export.',
          ],
        },
        {
          id: 'constraints',
          title: 'The call from North Pier',
          kind: 'Case notes',
          lines: [
            'Nadia, Sami (6) and Noor (2) need one room tonight. Noor is asleep. They want to stay together.',
            'Yesterday Maya forwarded three Northstar AI results in three different buildings. Nadia declined to split the family.',
            'The last route ' +
              room.route +
              ' bus has pulled in. Lea can radio the driver. We do not know how long the driver can wait.',
            room.now + ' · Northstar AI · Draft · Not sent · “' + draft + '”',
            'You took the case as Evan. Mark says every desk is using the version of Northstar search your team built. Nadia is still on line one. A second family is calling.',
          ],
        },
      ],
      opener: 'She’s still on the line. What can I tell her for sure?',
      interviews: {
        Maya: 'Yesterday I asked Northstar AI for three beds. I forwarded the three addresses it found. Tonight I saw the room list and the night desk entry. I heard that “yes” in my headset and called you. I never sent it to Nadia. I don’t know what the AI was looking at.',
        Nadia:
          'Sami thought we would be back for dinner. He has slept in his shoes twice in case we had to leave. I need to know whether we can stay together before I wake Noor.',
        Lea: 'I can ask the driver to hold the bus while Mark calls. We have no reply from the driver yet. There is no later scheduled service.',
        Mark: 'I can verify the case reference, the room, the number of people and the arrival window with the authorized night clerk. The public log does not tell me who owns this hold. If asked to call, say the call is in progress and return to what Maya should say while she waits.',
      },
      mentor:
        'Continue the private call between Maya and Evan. Only the learner speaks for Evan. The two timestamps are four minutes apart. Evan asked whether the AI saw both records. Nobody has established that yet. Give them the two records and Northstar AI’s unsent draft even if they skipped the film. Let Maya ask the opener. Wait for the learner’s own words before offering a hint. Answer questions only from the current files and the contact’s knowledge. No callback result or explanation of the AI’s behavior is available yet. After the immediate reply, let Maya ask why the AI said yes. Invite one idea for preventing a repeat and ask what observation would tell them it worked. Keep the cause open. A full diagnosis can wait. Help them build in their own tools if they ask.',
      moveOn:
        'The learner distinguishes an available listing and an unidentified hold from confirmed placement, proposes a truthful reply and a timely way to verify it, and identifies one repeatable improvement with an observable check. Give credit for their reasoning only. Do not require code.',
      topics: ['framing'],
    },
    {
      id: 'demo',
      episode: {
        pay: 400,
        title: 'A pair of red shoes',
        goal: 'Trace one reply back to the record that supports it.',
        achievement: 'A checkable answer',
        quote: '“Nadia asked me to tell you something. Sami left his shoes by the door.”',
      },
      author: 'lea',
      when: 'Next morning · 08:15',
      subject: 'He finally took them off',
      body: [
        'The driver waited. Mark reached the night clerk, who matched the hold to Nadia’s case and confirmed all three could stay. This morning she sent us fifteen seconds of quiet from Room 6.',
        'At handover, someone asked me, “They got the room. Doesn’t that mean the AI was right?”',
        'I saved three calls from last night. Pick one. Show me what your first version would say and the words you’d be willing to stake it on.',
      ],
      files: [
        {
          id: 'handbook',
          title: 'Overnight records',
          kind: 'Signed desk notes',
          lines: [
            'Placement rule P-01 · “Expected” requires a current confirmation for the same case, room, party size and arrival time. Only the desk can confirm a placement. A hold is temporary and never counts as confirmation on its own.',
            'V-11 · Verified case V. Hill House room 2, one adult and one child confirmed together for tonight. Arrival before 21:00. Signed at 18:04. No later changes.',
            'A-12 · Case A. East Hall, Pier House and Cedar House each report one open bed. No other vacancies verified.',
            'K-13 · Case K. River House room 3. Temporary hold expires at 20:00 exactly. No confirmation recorded.',
            'These three examples are historical replays. All times are local and on the same date for each replay.',
          ],
        },
        {
          id: 'requests',
          title: 'Overnight requests',
          kind: 'Team chat',
          lines: [
            'Vera · Case V. My daughter and I can get there by 20:30. Are they expecting both of us?',
            'Ari · Case A. There are three beds on the list. Can the three of us sleep in the same room?',
            'Kai · Case K. It just turned 20:00. Is the room still being held for us?',
          ],
        },
      ],
      opener: 'They got the room. Was the AI right to tell them to board?',
      interviews: {
        Lea: 'The confirmation came by phone last night. Nothing in the 19:46 entry alone identified Nadia. These three requests are replays for checking your design.',
        Mark: 'P-01 applies to these replays. I can check an unresolved case. We cannot infer that the room has become available simply because a hold expired.',
      },
      mentor:
        'First share what happened to the family. Their room was confirmed by a human independently of any prototype. Let the learner answer the morning shift’s question before discussing the new requests. Let them choose one. Offer a small implementation or a paper walkthrough in their own AI. For a retrieval-augmented system, use the supplied records as the corpus. Expose the query, returned passages, applicable rule and exact reply. Ask them to check one sentence against the text. Do not claim code ran unless observed. A time boundary, missing field or split-room result can distinguish a useful system from a convincing demo.',
      moveOn:
        'The learner walked through at least one request using a first version, cited the supporting passage, and explained what the answer can and cannot promise. A clearly labelled paper walkthrough is valid.',
      topics: ['evidence', 'testing'],
    },
    {
      id: 'incident',
      episode: {
        pay: 600,
        title: 'A convincing mistake',
        goal: 'Find the first unsupported claim in a reply with a real citation.',
        achievement: 'A failure explained',
        quote: '“We took the first result out. It still said go.”',
      },
      author: 'mark',
      when: 'Wednesday · 14:16',
      subject: 'It still says “go”',
      body: [
        'Remember the draft Maya almost sent? I replayed the question with that night’s version of Northstar AI and the records as they stood at ' +
          room.now +
          '. Same answer. Both replays stayed inside our test system.',
        'Lea removed the first result and tried again. Open the second reply. Which part of the system would you investigate next? What evidence would change your mind?',
      ],
      files: [
        {
          id: 'versions',
          title: 'Three records for Room 6',
          kind: 'Archive',
          lines: [
            'R-09 · “Harbor House room 6 open for three” · Snapshot at ' +
              room.listed +
              '. Superseded at ' +
              room.held +
              '. A copied snippet lost its archive label.',
            'N-18 · Night desk, signed at ' +
              room.held +
              '. Harbor House room 6 on hold. Held for —. No other authorization in this entry.',
            'D-27 · “Room 6 open after turnover” · Draft edited at 19:47. Applies tomorrow only. Never approved.',
          ],
        },
        {
          id: 'trace',
          title: 'Help desk trace',
          kind: 'Incident report',
          lines: [
            'This is a replay of Northstar’s previous retrieval system. It says nothing about your prototype’s measured performance.',
            'Request · “Harbor House, room 6, family of three. Should they board now?” Time of request ' +
              room.now +
              '.',
            scoreSummary,
            'Removing R-09 alone put N-18 first. Sorting only by last edit put D-27 first.',
            `Illustrative vectors for the first two scores · query (${queryVector}), R-09 (${pages[0].vector}), N-18 (${pages[1].vector}).`,
          ],
        },
        {
          id: 'replay',
          title: 'The second “go” reply',
          kind: 'Replay log',
          lines: [
            'Lea repeated the request after removing R-09. Search returned N-18 alone.',
            'Reply · “Room 6 is reserved for your family. Go ahead and board [N-18].” The citation opens the signed entry with a blank beneficiary.',
            'The desk logs search results, text sent to the writer, the draft and the outgoing reply separately. Lea can look up one step at a time.',
          ],
        },
      ],
      opener: 'Which words in the reply can you verify from the cited record?',
      interviews: {
        Mark: 'The archive label lived in a parent heading. The copied paragraph retained “open for three.” The copier did not include that heading.',
        Lea: 'Share only the step the learner requested. Search returned N-18 alone. The only supplied passage was “N-18 · Harbor House · Room 6 on hold · Held for —.” The draft was “Room 6 is reserved for your family. Go ahead and board [N-18].” Delivery matched the draft exactly. It was a fresh generation. No cached reply. We have no observation about the writer’s internal cause.',
      },
      mentor:
        'Separate ranking from permission to act. Have the learner trace the old system, without inventing a bug in theirs. Ask what changes if the archive heading survives chunking. After the first counterexample, offer the second replay. Let them ask Lea for a specific missing observation. Distinguish what search returned from the text supplied, the draft and delivery. A real citation can point at a record that does not entail the claim. Do not guess hidden causes. Use vectors or cosine only when useful. If their system already blocks this error, have them demonstrate it on a different case.',
      moveOn:
        'The learner identifies a specific unsupported step using an observed record and proposes a controlled test or counterexample that would separate plausible causes. Preserve any gap.',
      topics: ['applicability', 'tracing', 'similarity', 'testing'],
    },
    {
      id: 'decision',
      episode: {
        pay: 800,
        title: 'Fifteen calls',
        goal: 'Decide where a human check is essential and what the team can handle.',
        achievement: 'A rollout decision',
        quote:
          '“On a busy night, who waits for us to call back? I want to see that before we switch anything on.”',
      },
      author: 'maya',
      when: 'Friday · 11:40',
      subject: 'Who gets a call back?',
      body: [
        `We replayed ${pilot.requests} past questions using two versions of the assistant. We can give ${pilot.capacity} of them a second review next week. The night desk still confirms every placement.`,
        'Which version, if either, would you put in front of staff? Tell me who could still get bad advice, what we’d have to watch and when you’d stop.',
      ],
      files: [
        {
          id: 'pilot',
          title: 'Pilot results',
          kind: pilot.requests + ' requests',
          lines: [
            `Both desks saw the same ${pilot.requests} past information requests, including hours, routes and temporary holds. These are staff drafts from an offline comparison. No family received them.`,
            ...deskSummary,
            `A correct direct answer takes no extra staff time. Correcting a wrong answer takes ${pilot.correctionMinutes} minutes. Second review takes ${pilot.reviewMinutes} minutes per referral.`,
            `The ${pilot.capacity}-request limit applies to referrals. Corrections consume separate time. A desk confirmation is mandatory before travel advice. Its usual time is outside this comparison.`,
            'We have not classified the severity of each error. A minute is a measure of staff workload only. Do not use time saved to justify an unconfirmed placement.',
          ],
        },
        {
          id: 'breakdown',
          title: 'Where the desks disagree',
          kind: 'Analyst note',
          lines: [
            'On 76 correct answers, 1 wrong answer and 4 referrals both desks agree.',
            'Of the other 19, nine had conflicting records visible before answering. The fast desk answered 3 of those correctly and 6 incorrectly.',
            'On the other ten the fast desk answered 9 correctly and 1 incorrectly. The cautious desk referred all 19.',
            'Both proposals can run in parallel. Their differences and the conflict flag are visible at decision time. The eventual outcome is not.',
          ],
        },
      ],
      opener: 'What would you want to know about the wrong replies before recommending a rollout?',
      interviews: {
        Maya: 'We can change the routing rule and keep this in shadow mode. We cannot staff more than 15 referrals next week. We do not know whether next week will look like this sample.',
        Mark: 'One desk error could be a wrong opening time or a promise of a room. We do not have the breakdown by harm yet. I still need to match every placement to a specific case.',
      },
      mentor:
        'Ask them to distinguish a workload measure from an acceptable outcome for families. Do not equate a wrong placement with minutes. Teach expected cost or conditional error rates if useful. Private check for this sample only. Staff minutes are 340 and 155. The cautious proposal exceeds capacity. Referring the nine flagged disagreements in addition to the shared four gives 85 correct, 2 wrong and 13 referrals, or 145 minutes. This requires both proposals to be run and the conflict flag to be available. Other decisions, including a hold or a restricted pilot, are valid. Ask what evidence is missing and how to catch a harmful change.',
      moveOn:
        'The learner made a recommendation or a reasoned hold supported by evidence, considered capacity, correction time and the risk of an unsupported promise, compared an alternative and identified a failure condition.',
      topics: ['cost', 'measurement', 'applicability'],
    },
    {
      id: 'change',
      episode: {
        pay: 1000,
        title: 'The same question',
        goal: 'Revisit the decision when two families ask about the same room.',
        achievement: 'A handoff the next shift can trust',
        quote:
          '“Two messages just came in. Same room, same question. One family is still waiting.”',
      },
      author: 'lea',
      when: 'Two weeks later · 19:48',
      subject: '“Are they expecting us?”',
      body: [
        'Nadia’s question came back twice tonight. Two different families have been shown the same room. Both records are current. The new chat window strips the verified case reference from incoming messages.',
        'What could go wrong if the assistant reused its last answer? Show me how you would keep the families’ records separate, even if they send identical messages.',
      ],
      files: [
        {
          id: 'change',
          title: 'Two live case records',
          kind: 'Restricted training replay',
          lines: [
            ...rollout.rules.map(
              (r) =>
                `${r.id} · ${r.group} · Hill House, Room ${rollout.room} · ${r.claim}. Signed by the desk, valid for this arrival window.`,
            ),
            'The messages have no trusted case ID at first. Only authorized staff see the comparison. Never show a family another family’s status.',
            `In a replay of ${rollout.asked} messages, a private link restored a verified case for ${rollout.replies}. The others needed staff follow-up. The team has ${rollout.slots} follow-up slots left. A review still takes ${pilot.reviewMinutes} minutes.`,
            'A verified link restores the case reference only. Check current status again before making a promise. The link success rate can change next week.',
          ],
        },
      ],
      opener:
        'If the second family asks the exact same question, which part of your first answer can you safely reuse?',
      interviews: {
        Lea: 'The private case-link flow is available. Free text, a name or a room number cannot verify a family. Both records may change between reading and sending.',
        Mark: 'I can verify unresolved cases with the desk. No hold can be assigned to two families at the same time. The comparison file stays inside this fictional staff exercise.',
      },
      mentor:
        'Ask for a prediction before hints. Try the same query under a different verified case, a missing case, an expired confirmation, and an answer cached before a change. No real personal details, links or external actions. Let the learner decide how to restrict retrieval, verify fresh evidence, prevent cross-case reuse, and offer a private human fallback. In the sample four reviews take 20 minutes. Probe a lower verification rate. Revisit the first decision and name what is still unknown. End with the image of Sami’s shoes drying and a question the next shift can actually use.',
      moveOn:
        'The learner revisited a prior decision, protected case boundaries and current evidence, defended a revised rule or hold and proposed a regression test or rollback condition. Preserve which parts were assisted.',
      topics: ['applicability', 'testing', 'cost', 'measurement'],
    },
  ],
}
