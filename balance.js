function waterBalance({ rain, area, efficiency, capacity, demand, initial = 0 }) {
  if (!rain.length || ![...rain, area, efficiency, capacity, demand, initial].every(x => Number.isFinite(x) && x >= 0)
      || efficiency > 1 || initial > capacity) {
    throw new RangeError('Use nonnegative values, a collection rate of 0–100%, and initial storage within capacity.');
  }
  let stored = initial;
  return rain.map(mm => {
    const captured = mm * area * efficiency;
    const available = stored + captured;
    if (!Number.isFinite(available)) throw new RangeError('Values are too large to model.');
    const retained = Math.min(available, capacity);
    const overflow = available - retained;
    const supplied = Math.min(demand, retained);
    stored = retained - supplied;
    return { captured, overflow, supplied, unmet: demand - supplied, stored };
  });
}
if (typeof module !== 'undefined') module.exports = { waterBalance };
