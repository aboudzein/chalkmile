import { buildIndex, retrieve, split, tokens, count, score } from './engine.mjs'
export const docs = [
  {
    title: 'Account settings',
    text: [
      'Change your display name under Profile.',
      'To share account access, invite a teammate by email.',
      'A shared workspace has a single owner.',
      'Owners can remove inactive members in Settings.',
    ].join('\n'),
  },
  {
    title: 'Files & folders',
    text: [
      'Create a folder using the New button.',
      'You can recover a deleted file from Trash for 30 days.',
      'Emptying Trash permanently removes its contents immediately.',
      'Each upload has a limit of 2 GB.',
      'To share a file, select Copy link.',
    ].join('\n'),
  },
  {
    title: 'Plans & billing',
    text: [
      'The Starter plan includes 10 GB of storage.',
      'The Pro plan includes 100 GB of storage.',
      'Download your monthly invoice in Billing.',
      'You can cancel a subscription at the end of the month.',
    ].join('\n'),
  },
  {
    title: 'Team handbook',
    text: [
      'To file a support ticket, share your file name, device type, operating system version, browser version and a screenshot with the support team.',
      'Support hours are Monday to Friday from 9 am to 5 pm.',
      'To join a team, ask the owner for an invitation.',
      'Team owners can rename a workspace.',
    ].join('\n'),
  },
]
export const missions = [
  {
    name: 'Sources',
    title: 'Give your agent a source',
    question: 'How long can I recover a deleted file?',
    task: 'Pine Drive’s support agent has a question it can’t answer. Choose one document to give it as evidence.',
    hint: 'Which document describes what happens to a file after it leaves a folder?',
    concept: 'Grounding',
    link: 'CT05',
    lesson:
      'Retrieval-augmented generation (RAG) starts by finding evidence. Put that evidence beside the question so a model can answer from it. Here you acted as the retriever. The preview quotes the best matching sentence.',
    win: 'The answer now has a source. You picked the file by hand. Next, try giving the agent a smaller piece of it.',
  },
  {
    name: 'Chunks',
    title: 'Keep the exception in view',
    question: 'How long can I recover a deleted file? What if I empty Trash?',
    task: 'Only one passage fits. Keep the 30-day rule and its exception together in at most two sentences. Change how the file is split.',
    hint: 'A window of two sentences pairs 1 with 2, then 3 with 4. Reuse one sentence so a window also covers 2 and 3.',
    concept: 'Sliding windows',
    link: 'SQ03',
    lesson:
      'A chunk is a passage retrieved as a unit. Move the window by size minus overlap. A little overlap keeps related sentences together across a boundary, but grows the index.',
    win: 'The agent sees the rule and the exception together. Now make it find that passage without a human choosing the file.',
  },
  {
    name: 'Search',
    title: 'Teach search a new vocabulary',
    question: 'Can I restore a trashed document?',
    task: 'The customer uses different words from the handbook. Map their three words to the terms in the policy, then search all four files.',
    hint: 'Match an action to an action, a file state to a state, and an object to an object. The policy says “recover a deleted file”.',
    concept: 'Token normalization',
    link: 'CO04',
    lesson:
      'We split text into words, drop common words and use a map to give equivalent terms one spelling. A frequency map then counts occurrences in each passage. This small dictionary only handles the phrases you teach it.',
    win: 'Your search found the policy across four files. The dictionary solved this wording mismatch. Can it pick the best result when multiple passages match?',
  },
  {
    name: 'Ranking',
    title: 'Fix a misleading match',
    question: 'How do I share a file?',
    task: 'A support ticket repeats “file” and outranks the sharing instructions. Change how matches are scored so the actual instructions come first.',
    hint: 'Look at the first two results. Dividing the raw count by both vector lengths reduces the advantage of repeated words in a long passage.',
    concept: 'Cosine similarity',
    link: 'X04',
    lesson:
      'Think of a passage as one count per word. Multiply corresponding counts and add them to get a dot product. Divide by both vector lengths to compare direction. These are word counts, so similar meanings still need shared terms or aliases.',
    win: 'The short instructions now beat the repetitive ticket. Next, answer a question that needs two different documents.',
  },
  {
    name: 'Context',
    title: 'Bring two facts together',
    question: 'What storage does Starter include and what is the upload limit?',
    task: 'Find the storage allowance and the upload limit. Pass the smallest set of passages that covers both facts to the answer writer.',
    hint: 'Look for 10 GB and 2 GB in different documents. Each extra passage uses more space in the model’s input.',
    concept: 'Top-k retrieval',
    link: 'CO03',
    lesson:
      'Top-k means keeping up to k highest-scoring matches. One passage may miss a fact. Too many passages cost space and add noise. Retrieve the smallest useful set and cite each source.',
    win: 'The agent can cite a separate passage for each limit. Next, see what happens when the answer is missing.',
  },
  {
    name: 'Evaluation',
    title: 'Know when to say “I don’t know”',
    question: 'Does Starter support encrypted backups?',
    task: 'The files mention Starter and support, but say nothing about encrypted backups. Set a minimum word coverage and run the test questions. Keep useful answers and reject unsupported ones.',
    hint: 'Compare the highest coverage among unsupported questions with the lowest coverage among supported ones. Choose a cutoff between them.',
    concept: 'Testing a threshold',
    link: 'FN04',
    lesson:
      'Coverage is the fraction of distinct query terms found across the selected passages. A cutoff can reduce weak answers but word overlap cannot prove a claim. Always inspect citations and try fresh examples.',
    win: 'The agent passed the sample checks. Try it on a new document and inspect its citations before trusting the result.',
  },
]
export const defaults = {
  source: -1,
  size: 1,
  overlap: 0,
  aliases: {},
  cosine: false,
  limit: 1,
  threshold: 0,
}
export const reference = {
  source: 1,
  size: 2,
  overlap: 1,
  aliases: { restore: 'recover', trashed: 'deleted', document: 'file' },
  cosine: true,
  limit: 2,
  threshold: 0.6,
}
export function configuration(stage, input) {
  // Later experiments start from a known-good baseline so they can be explored in any order.
  const config = { ...defaults }
  config.source = stage === 0 ? input.source : 1
  if (stage === 0) config.size = 20
  if (stage >= 1)
    for (const key of ['size', 'overlap']) config[key] = (stage === 1 ? input : reference)[key]
  if (stage >= 2) config.aliases = (stage === 2 ? input : reference).aliases
  if (stage >= 3) config.cosine = (stage === 3 ? input : reference).cosine
  if (stage >= 4) config.limit = (stage === 4 ? input : reference).limit
  if (stage === 5) config.threshold = input.threshold
  return config
}
export function pipeline(stage, input, question = missions[stage].question) {
  const config = configuration(stage, input)
  const files = stage < 2 ? docs.filter((_, i) => i === config.source) : docs
  const index = buildIndex(files, config)
  const result = retrieve(index, question, config)
  return { ...result, config, files }
}
export const checks = [
  { question: missions[5].question, answer: null },
  { question: 'Can I restore a trashed document?', answer: /30 days/ },
  { question: 'What is the Starter storage allowance?', answer: /10 GB/ },
  { question: 'Can Starter sync family storage?', answer: null },
  { question: 'What is the upload limit?', answer: /2 GB/ },
]
export function evaluate(input) {
  return checks.map(({ question, answer }) => {
    const result = pipeline(5, input, question)
    const ok = answer
      ? result.accepted && quotes(result, result.config).some((hit) => answer.test(hit.text))
      : !result.accepted
    return { question, wanted: answer ? 'Answer' : 'Decline', ok, ...result }
  })
}
export function verdict(stage, input, result) {
  const best = result.hits[0]?.text ?? ''
  const joined = result.hits.map((hit) => hit.text).join(' ')
  const recovery = best.includes('30 days')
  const pass = [
    recovery,
    recovery && best.includes('Emptying') && split(best).length <= 2,
    recovery && Object.entries(reference.aliases).every(([key, val]) => input.aliases[key] === val),
    best.includes('Copy link'),
    joined.includes('10 GB') && joined.includes('2 GB') && result.hits.length === 2,
    stage === 5 && evaluate(input).every((row) => row.ok),
  ][stage]
  const fail = [
    'This file doesn’t contain a recovery period. Try a different source.',
    'Check the retrieved passage. It needs both the 30-day rule and the exception, with no extra sentence.',
    'Some terms are missing or mapped to a different meaning. Compare all three words with the policy.',
    'The first result is about a support ticket. How could you stop repeated words from winning?',
    result.hits.length > 2
      ? 'Both facts fit in fewer passages. Reduce the limit to leave out repeated context.'
      : 'One limit is missing. Check which file holds the other number.',
    'Some questions still fail. Compare the coverage percentages in the test results and adjust the cutoff.',
  ][stage]
  return { pass, message: pass ? missions[stage].win : fail }
}
// An extractive preview selects source sentences. A connected agent can compose a response from the same evidence.
export function quotes(result, config) {
  if (!result.accepted) return []
  const covered = new Set(),
    query = count(result.terms)
  return result.hits.flatMap((hit, i) => {
    const candidates = split(hit.text)
      .map((text) => ({ text, weight: score(query, count(tokens(text, config.aliases)), true) }))
      .sort((a, b) => b.weight - a.weight)
    // Only add a sentence if it covers a part of the question we have not answered.
    const best = candidates.find((s) =>
      tokens(s.text, config.aliases).some((t) => query.has(t) && !covered.has(t)),
    )
    if (!best) return []
    for (const term of tokens(best.text, config.aliases)) covered.add(term)
    return [{ text: best.text, number: i + 1 }]
  })
}

// A second task checks transfer independently from the learner's project run.
export const practiceCases = [
  [
    'A customer asks whether a weekend delivery costs extra. Which evidence would let an agent answer?',
    ['A list of products', 'A delivery price table by day', 'A successful Saturday delivery'],
    1,
    'A Saturday delivery shows that it is possible. Pricing by day is needed to compare costs.',
  ],
  [
    'A guide has six sentences. Each three-sentence window keeps the previous window’s last sentence. What comes immediately after sentences 1–3?',
    ['2–4', '4–6', '3–5'],
    2,
    'Move by three minus one. The second window starts at sentence three and keeps it as context.',
  ],
  [
    'A map sends “bill” and “receipt” to “invoice”. Count “bill receipt invoice” after mapping. How many distinct keys are there?',
    ['1', '2', '3'],
    0,
    'All three become the same key, invoice, with a frequency of three.',
  ],
  [
    'A passage is accidentally duplicated inside one chunk. Every word count doubles. What happens to its nonzero cosine similarity with a fixed query?',
    ['It doubles', 'It stays the same', 'It halves'],
    1,
    'Both the dot product and the passage length double. The ratio stays the same.',
  ],
  [
    'Your question needs a price and a deadline. The ranked passages cover price, price, deadline, support. What is the smallest top k that covers both facts?',
    ['1', '2', '3'],
    2,
    'The first two results repeat the price. The first deadline enters at position three.',
  ],
  [
    'The cutoff accepts coverage of at least 60%. Which input would catch an accidental change from ≥ to >?',
    ['60%', '59%', '61%'],
    0,
    'Only exact equality gives different results. A good test targets the boundary.',
  ],
]
