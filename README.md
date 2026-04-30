# Google Foobar Challenge Solutions

Portfolio-ready implementations for the five Google Foobar levels shown in the
reference repository. Each challenge keeps the original Foobar-style
`solution(...)` entry point, plus a focused README and unit tests.

These are independent Python implementations intended to show algorithmic
problem solving, clean structure, and test coverage. If you are currently taking
Foobar yourself, treat this project as a study reference after you have tried the
problems first.

## Project Structure

```text
level_01/
  lance_and_janice/
level_02/
  dont_get_volunteered/
  ion_flux_relabeling/
level_03/
  queue_to_do/
  grandest_staircase/
  fuel_injection_perfection/
level_04/
  distract_the_trainers/
  running_with_bunnies/
level_05/
  dodge_the_lasers/
```

Every challenge folder contains:

- `solution.py` with the Foobar `solution(...)` function
- `test_solution.py` with regression and edge-case tests
- `README.md` with the approach, complexity, and examples

## Challenge Map

| Level | Challenge | Main idea |
| --- | --- | --- |
| 1 | Lance and Janice | Atbash substitution cipher |
| 2 | Don't Get Volunteered | Breadth-first search on knight moves |
| 2 | Ion Flux Relabeling | Parent lookup in a postorder-labeled perfect binary tree |
| 3 | Queue To Do | XOR range pattern |
| 3 | The Grandest Staircase of Them All | Dynamic programming for distinct partitions |
| 3 | Fuel Injection Perfection | Greedy binary reduction |
| 4 | Distract the Trainers | Graph construction plus Edmonds blossom matching |
| 4 | Running with Bunnies | Floyd-Warshall plus permutation search |
| 5 | Dodge the Lasers | Beatty sequence recurrence using exact integer arithmetic |

## Run Tests

From the project root:

```bash
python3 -m unittest discover -s . -p "test_*.py"
```

No third-party packages are required.

## Notes

Foobar originally allowed Python 2 or Java, with a strict `solution(...)`
interface. This project uses modern Python 3 syntax in the tests and packaging,
while keeping the solution functions small and dependency-free.
