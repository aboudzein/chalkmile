// The fictional records travel together, from the case file to the coach's sketch.
export const room = {
  site: 'Harbor House',
  number: 6,
  beds: 3,
  listed: '19:42',
  held: '19:46',
  now: '19:48',
  route: 12,
}
// The suggestion Maya heard in her headset. Nadia never received it.
export const draft = 'Yes. They’re expecting all three of you. Get on the bus.'
export const pages = [
  {
    id: 'R-09',
    name: 'Room list',
    claim: 'Open',
    score: 1,
    status: 'Archived · ' + room.listed,
    scope: 'Before the hold',
    vector: [6, 8],
  },
  {
    id: 'N-18',
    name: 'Night desk',
    claim: 'Hold',
    score: 0.96,
    status: 'Signed · ' + room.held,
    scope: 'Family unspecified',
    vector: [4, 3],
  },
  {
    id: 'D-27',
    name: 'Turnover plan',
    claim: 'Open',
    score: 0.72,
    status: 'Draft · 19:47',
    scope: 'Tomorrow only',
  },
]
export const queryVector = [3, 4]
export const pilot = {
  requests: 100,
  capacity: 15,
  correctionMinutes: 40,
  reviewMinutes: 5,
  desks: [
    { name: 'Fast desk', correct: 88, wrong: 8, referred: 4 },
    { name: 'Cautious desk', correct: 76, wrong: 1, referred: 23 },
  ],
}
export const rollout = {
  room: 8,
  rules: [
    { id: 'H-21', group: 'Case A', claim: 'Confirmed' },
    { id: 'H-22', group: 'Case B', claim: 'Waiting' },
  ],
  asked: 20,
  replies: 16,
  slots: 5,
}

// Compact versions for text-only clients. Each one contains current evidence only.
export const sketches = {
  brief: [
    room.site + ' · Room ' + room.number + ' · Sleeps ' + room.beds,
    room.listed + '   Room list    Available',
    room.held + '   Night desk   On hold · Held for —',
    room.now + '   North Pier   Last bus at the curb',
    'Northstar AI · Draft · Not sent',
    '“' + draft + '”',
  ].join('\n'),
  demo: [
    'Vera   →  Written confirmation   →  Can we go?',
    'Ari    →  Three separate beds    →  Can we stay together?',
    'Kai    →  Hold until 20:00       →  Still ours at 20:00?',
  ].join('\n'),
  incident: [
    'Source    Match     State    Record',
    ...pages.map(
      (p) => p.id + '      ' + p.score.toFixed(2) + '      ' + p.claim + '     ' + p.status,
    ),
    '',
    'Replay    N-18 (hold) → ? → ? → “Go” [N-18]',
  ].join('\n'),
  decision: [
    String(pilot.requests + ' requests').padEnd(16) + 'Correct  Wrong  Referred',
    ...pilot.desks.map(
      (d) =>
        d.name.padEnd(16) + String(d.correct).padEnd(9) + String(d.wrong).padEnd(7) + d.referred,
    ),
    'Review slots    ' + '□'.repeat(pilot.capacity) + '  ' + pilot.capacity,
  ].join('\n'),
  change: [
    'Room ' + rollout.room + ' · “Are they expecting us?”',
    ...rollout.rules.map(
      (r, i) => (i ? '└' : '├') + '─ ' + r.group + ' → ' + r.id + ' → ' + r.claim,
    ),
  ].join('\n'),
}
const fast = pilot.desks[0]
export const conceptSketches = {
  framing: 'Three separate beds  |  One room for three',
  evidence: 'Confirmation  →  Which family? Which room? Until when?',
  testing: '19:59  →  20:00 (hold ends)  →  20:01',
  tracing: 'Search Hold → text sent ? → draft ? → reply Go',
  applicability: room.listed + ' list  →  ' + room.held + ' hold  →  ' + room.now + ' call',
  similarity:
    'Query (' +
    queryVector +
    ') and ' +
    pages[0].id +
    ' (' +
    pages[0].vector +
    ') point in the same direction. ' +
    pages[1].id +
    ' (' +
    pages[1].vector +
    ') points at a different angle.',
  measurement:
    'Fast desk   ' +
    fast.correct +
    ' correct / ' +
    pilot.requests +
    ' requests   |   ' +
    fast.correct +
    ' correct / ' +
    (fast.correct + fast.wrong) +
    ' direct answers',
  cost:
    '1 correction = ' +
    pilot.correctionMinutes +
    ' min   |   ' +
    pilot.correctionMinutes / pilot.reviewMinutes +
    ' reviews × ' +
    pilot.reviewMinutes +
    ' min = ' +
    pilot.correctionMinutes +
    ' min',
}
