// Work through a small analogy, then return to the learner's own evidence.
export const examples = {
  framing: {
    example:
      'A music teacher needs three seats together. Three empty seats in different rows and three adjacent seats both look like “3” in a count. The seating chart distinguishes them.',
    transfer: 'Which part of Nadia’s request disappears when an assistant counts beds?',
  },
  evidence: {
    example:
      'A workshop email says that seats have been set aside, but leaves the list of attendees blank. It supports a claim about seats. What evidence would connect one seat to a particular caller?',
    transfer: 'Which exact words let you say who is expected, where, and until when?',
  },
  testing: {
    example:
      'A gate pass expires at noon. A clock-aware check and an unconditional yes both let someone through at 11:59. Try again at exactly noon to tell the checks apart.',
    transfer: 'What happens at the expiry time of Kai’s hold? What would be a different test?',
  },
  tracing: {
    example:
      'A calendar says Tuesday. Search, context and draft all say Tuesday. The delivered reminder says Thursday. Inspect the step between draft and delivery before speculating about why it changed.',
    transfer:
      'Use Lea’s replay to isolate a different failure. Which two neighboring observations would you compare?',
  },
  applicability: {
    example:
      'A library pass has to be active and belong to the borrower. A valid date alone leaves one condition unknown. What should happen if the borrower field is missing?',
    transfer: 'Find a recently edited record that still cannot support an answer tonight.',
  },
  similarity: {
    example:
      'Compare (1,2) and (2,4). Their dot product is 10. Their lengths multiply to √5 × √20 = 10. Cosine is 1 even when the second arrow is longer. These coordinates do not encode authorization.',
    transfer:
      'Calculate the scores for the two Room 6 records. Which survives a cutoff of 0.99? What could that hide from the writer?',
  },
  measurement: {
    example:
      'A desk gets 20 requests. It answers 10 and makes one error. The error affects 1 in 20 requests and 1 in 10 direct answers. Each fraction answers a different question.',
    transfer: 'What would each denominator hide if one desk escalated almost every request?',
  },
  cost: {
    example:
      'For 10 similar requests, suppose one error on average costs 30 minutes to correct. Answering costs 3 minutes per request on average. Referring each request costs 4. If correction time doubles, the cheaper action changes.',
    transfer:
      'When does a five-minute review save staff time? What kind of mistake would you block regardless of time saved?',
  },
}
