# Logic-building practice


Trace each case by hand, write your own code, then compare with the [worked answers](solutions.md).

## P01

**Rectangle area.** Return the area of a rectangle with two integer sides in [0, 1000].

Test cases: (7, 4) → 28, (0, 4) → 0.

<details><summary>Hint</summary>

Identify the operation and its maximum result before coding.

</details>

## P02

**Split a duration.** Convert nonnegative seconds to hours, leftover minutes, and leftover seconds.

Test cases: 3661 → (1, 1, 1), 3599 → (0, 59, 59), 0 → (0, 0, 0).

<details><summary>Hint</summary>

Find the quotient and remainder at each step.

</details>

## P03

**Prime check.** Decide whether an integer is prime. Values below two are outside the prime domain.

Test cases: -7 and 1 are false. 2 and 29 are true. 25 is false.

<details><summary>Hint</summary>

Factor pairs constrain the search boundary.

</details>

## P04

**Greatest common divisor.** Implement GCD for two nonnegative integers. Define GCD(0, 0) as zero.

Test cases: (48, 18) → 6, (0, 7) → 7.

<details><summary>Hint</summary>

Replacing one argument with the remainder preserves common factors.

</details>

## P05

**Rotate left.** Return a sequence rotated left by a nonnegative number of steps. Empty sequences are valid.

Test cases: [1,2,3,4,5], k=7 → [3,4,5,1,2]. Empty stays empty.

<details><summary>Hint</summary>

Reduce steps modulo length after handling empty input.

</details>

## P06

**ASCII palindrome.** Compare ASCII letters and digits ignoring case and skipping other characters. Assume ASCII input.

Test cases: "A man, a plan, a canal: Panama!" is true. "ab" is false. Empty is true.

<details><summary>Hint</summary>

Use two indexes and process characters from the outside in.

</details>

## P07

**Frequency map.** Count how often each string appears in a sequence of tokens.

Test cases: [pear, apple, apple] gives apple=2 and pear=1. Empty gives an empty map.

<details><summary>Hint</summary>

A missing key starts at zero.

</details>

## P08

**Stable priority order.** Order jobs by ascending priority and keep the original relative order for jobs of equal priority.

Test cases: [(2,Pear),(1,Apple),(2,Plum)] → Apple, Pear, Plum.

<details><summary>Hint</summary>

Use a stable sort with a key or strict comparison on priority alone.

</details>

## P09

**Strict numeric field.** Parse one signed ASCII decimal integer in the range [-32768, 32767]. Permit a leading minus only. Reject anything else.

Test cases: "-32768" and "42" succeed. "+1", "1x", and "32768" fail.

<details><summary>Hint</summary>

Validate the complete token and check the range before returning.

</details>

## P10

**Adjacent pairs.** Return the neighboring pairs of a finite sequence in order. Do not wrap the last item to the first.

Test cases: [2,4,6] → [(2,4),(4,6)]. Zero or one item gives no pairs.

<details><summary>Hint</summary>

Start with the first item, then pair each next item with its predecessor.

</details>

## P11

**Bounded counter.** Implement a counter whose initial value is zero and whose increments fail when its nonnegative limit is reached.

Test cases: Limit 2 gives true, true, false and value 2. Limit 0 immediately rejects.

<details><summary>Hint</summary>

Make the limit a construction invariant and check before updating.

</details>

## P12

**Merge sorted runs.** Merge two sorted integer sequences, taking from the left run on equality.

Test cases: [1,3,8] and [2,3] → [1,2,3,3,8]. Merging with an empty run copies the other.

<details><summary>Hint</summary>

The smallest remaining item is one of the current heads.

</details>

## P13

**Lower bound.** Return the first index whose sorted value is at least a key, or length if all entries are smaller.

Test cases: [1,3,3,8], key 3 → 1. Key 9 → 4. Empty → 0.

<details><summary>Hint</summary>

Keep an unknown interval bounded by known smaller and known large-enough regions.

</details>

## P14

**Maximum subarray.** Find the greatest sum of a nonempty contiguous span. Inputs contain at most 1000 values in [-1000,1000]. Reject empty input.

Test cases: [-8,-3,-5] → -3. [-2,1,-3,4,-1,2,1,-5,4] → 6.

<details><summary>Hint</summary>

Track the best sum ending at the current position.

</details>

## P15

**Shortest unweighted path.** Find the minimum number of directed edges from a valid source vertex to a valid target. Vertices use zero-based contiguous indexes.

Test cases: With 0→1, 0→2, 1→3, 2→3, the distance 0→3 is 2. An unreachable target yields -1.

<details><summary>Hint</summary>

Use a queue and mark when entering the frontier.

</details>

## P16

**Balanced brackets.** Accept strings of (), [], and {} only when every bracket is correctly matched and nested. Other characters are invalid.

Test cases: "([]{})" and empty pass. "([)]", "]", and "x" fail.

<details><summary>Hint</summary>

Keep unmatched openings in stack order.

</details>

## P17

**Longest unique window.** Return the length of the longest substring of distinct ASCII characters.

Test cases: "abba" → 2, "abcabcbb" → 3, empty → 0.

<details><summary>Hint</summary>

For a repeated character, move the left boundary beyond its previous in-window position.

</details>

## P18

**Top frequencies.** Report up to k different strings by descending count, then ascending lexical order. k is nonnegative.

Test cases: [a,b,b,c,c,a,d], k=2 gives [a,b]. k=0 yields empty.

<details><summary>Hint</summary>

Count first, then sort the distinct keys with a tie-break.

</details>

## P19

**Merge closed intervals.** Merge overlapping closed intervals whose start is no greater than their end. A shared endpoint counts as an overlap.

Test cases: [(1,3),(3,5),(7,8)] → [(1,5),(7,8)]. Empty yields empty.

<details><summary>Hint</summary>

Sort by start, then compare against the output's final interval.

</details>

## P20

**Least recently used cache.** Build a fixed-capacity cache for integer keys and values. Reads promote entries. Writes update or promote existing keys. At capacity, evict the oldest key. A zero-capacity cache stores nothing.

Test cases: With capacity 2, put keys 1 and 2, read 1, put 3. Key 2 must be absent.

<details><summary>Hint</summary>

Combine fast lookup with a list of recency, or a built-in ordered map supporting the same operations.

</details>
