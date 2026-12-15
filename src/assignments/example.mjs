import {
  advance,
  assignment,
  emptyJournal,
} from '../../supabase/functions/learn/assignments/journal.mjs'

// A separate, read-only learner story. Never append these records to a personal journal.
export const sample = [
  {
    message: 'brief',
    status: 'resolved',
    summary:
      'Nora chose to tell Nadia that Maya was still checking, keep her on the line and have Mark verify the hold while Lea called the driver. She would flag any promise without a matching confirmation.',
    evidence: [
      {
        skill: 'framing',
        level: 'understand',
        support: 'independent',
        observation:
          'Compared families who both need three beds but only one of whom can split up. Identified how counting beds loses a condition that changes the answer.',
      },
    ],
  },
  {
    message: 'demo',
    status: 'resolved',
    summary:
      'Her AI made a lookup. Nora checked Vera’s arrival against V-11, then changed the arrival time. The lookup never read the cutoff.',
    evidence: [
      {
        skill: 'evidence',
        level: 'use',
        support: 'guided',
        observation:
          'Checked Vera’s party size and 20:30 arrival against the confirmation in V-11.',
      },
    ],
  },
  {
    message: 'incident',
    status: 'resolved',
    summary:
      'Nora identified a perfect text match on an archived record. She tested the timestamp filter, then used the second replay to find an unsupported promise even with the correct record.',
    evidence: [
      {
        skill: 'applicability',
        level: 'diagnose',
        support: 'independent',
        observation:
          'Repeated the query with and without the archived snapshot. The hold became the top result only when she excluded superseded records.',
      },
      {
        skill: 'similarity',
        level: 'understand',
        support: 'independent',
        observation:
          'Explained why doubling a word-count vector leaves its direction unchanged and why a perfect match says nothing about approval.',
      },
    ],
  },
  {
    message: 'decision',
    status: 'resolved',
    summary:
      'Nora proposed keeping the pilot offline. Reviewing the four shared referrals and nine flagged disagreements took 145 minutes including corrections. She wanted to classify the two remaining errors before launch.',
    evidence: [
      {
        skill: 'cost',
        level: 'diagnose',
        support: 'independent',
        observation:
          'Separated review volume from correction time and located six of eight wrong answers in the flagged group.',
      },
    ],
  },
  {
    message: 'change',
    status: 'paused',
    summary:
      'The new chat dropped the case reference. Nora proposed using a verified case link, never reusing a personal answer across cases and asking a person to review unmatched requests.',
    next_question: 'If only 12 of 20 cases can be verified, what happens to the five review slots?',
    evidence: [
      {
        skill: 'applicability',
        level: 'design',
        support: 'independent',
        observation:
          'Designed a test using two cases with identical text, then an expired confirmation for the same case. Each required a different reply.',
      },
    ],
  },
]
// Freeze the example at each episode. Reading episode one should not show
// earnings, skill evidence or decisions from later in Nora’s story.
export const exampleJournals = sample.reduce((snapshots, entry) => {
  const before = snapshots.at(-1) ?? emptyJournal()
  const current = advance(
    before,
    {
      assignment_id: assignment.id,
      version: assignment.version,
      revision: before.revision,
      entries: [entry],
    },
    { source: 'mcp' },
  )
  return [...snapshots, current]
}, [])
export const exampleJournal = exampleJournals.at(-1)
export const conversation = [
  [
    ['Nora', 'Build a search assistant that answers from our files and gives Maya a link.'],
    [
      'AI mentor',
      'I can build that. Maya already has two records. Which sentence can she say while Mark checks?',
    ],
    [
      'Nora',
      '“I found a room for three. I’m checking if it’s yours. Can you stay on the line with me?” Ask Lea to radio the driver now.',
    ],
    ['AI mentor', 'Yesterday our count was right. What would have to change in the search?'],
    [
      'Nora',
      'Two groups can ask for three beds, but only one can split up. Keep the family requirement. I’d check the logs for promises without a matching confirmation.',
    ],
  ],
  [
    [
      'AI mentor',
      'My lookup says “Yes, both of you are expected at Hill House [V-11].” Which part would you check?',
    ],
    ['Nora', 'V-11 covers the two of them in Room 2. Their 20:30 arrival is before 21:00.'],
    ['AI mentor', 'What would you change in the request to test the lookup?'],
    [
      'Nora',
      'Make it 21:01. I checked the lookup and it never reads the arrival time. It would say yes again.',
    ],
  ],
  [
    [
      'Nora',
      'The archived page scored 1.00. Raising the cutoff to 0.99 keeps the mistake and loses the signed entry. What is this score measuring?',
    ],
    [
      'AI mentor',
      'Think of an arrow pointing 3 across and 4 up. The old snapshot points 6 across and 8 up. What changed?',
    ],
    [
      'Nora',
      'Its length doubled. It still points the same way. Any positive multiple of a nonzero vector does that.',
    ],
    ['AI mentor', 'That’s what cosine measures. What did your search actually need to know?'],
    [
      'Nora',
      'When the snapshot was superseded. Excluding it puts the signed entry first. But look at the second replay. Did the writer even see the empty field?',
    ],
    [
      'Lea',
      'Yes. I pulled the exact input. It ends with “Held for —.” The first draft says “reserved for your family.”',
    ],
    [
      'Nora',
      'So the first unsupported promise is in the draft. The real citation just makes it sound convincing. I’d test a blank field against a confirmed case.',
    ],
  ],
  [
    ['AI mentor', 'The cautious desk makes only one mistake. Would you ship it?'],
    [
      'Nora',
      'It needs 23 reviews. We only have 15 slots. Six of the fast desk’s eight errors came from nine disputed cases we can flag before answering.',
    ],
    ['AI mentor', 'What would your alternative cost the team?'],
    [
      'Nora',
      'Keep the four shared referrals and add those nine. Thirteen reviews at five minutes and two corrections at forty make 145 minutes. I’d keep it offline until we know if either error promised someone a room.',
    ],
  ],
  [
    ['AI mentor', 'Room 8. Identical messages. How would you test the new chat?'],
    [
      'Nora',
      'Ask as A and then as B. Make sure B never gets A’s confirmation. Then expire A’s confirmation and ask as A again. A case match alone won’t catch that.',
    ],
    [
      'AI mentor',
      'In this sample 16 case links worked, so four need a person. What would make you reconsider?',
    ],
    ['Nora', 'What happens to our queue if only 12 links work? Let’s pick that up tomorrow.'],
  ],
]
