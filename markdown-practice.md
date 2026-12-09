# The dice example

## What it does
The program generates five random numbers and adds them together.
This simulates a dice being rolled 5 times and then displays the total sum of these numbers.

* `Die` - Represents a single die object. Its `roll()` method generates a random number between 1 and 6.
* `Hand` - Contains five die objects. Its `roll()` method rolls all five dice, while `total()` calculates their combined value.

`Die` and `Hand` are located in  - [dice.py](src/dice/dice.py)

## The code

```python
def roll(self) -> list[int]:
    """Roll all the dice and return their values."""
    return [die.roll() for die in self.dice]
```

The `roll()` method goes through all the dice in the Hand object and calls `roll()` on each one. It returns a list containing the results from all five dice.

I chose this method because it demonstrates how the Hand class works with multiple Die objects to roll them together.

## Measurements

| Method            | Cyclomatic complexity     | Cognitive complexity |
|:------------------|--------------------------:|---------------------:|
| `Die.__init__()`  | 3                         |                    2 |
| `Die.roll()`      | 1                         |                    0 |
| `Hand.__init__()` | 3                         |                    1 |
| `Hand.roll()`     | 2                         |                    0 |
| `Hand.total()`    | 3                         |                    1 |

The measurements were generated using `uv run poe metrics`. Cyclomatic complexity measures the number of independent paths through a method, while cognitive complexity measures how difficult the code is to understand. Lower values generally indicate less complex code, making it easier to understand, test and maintain.

## Test coverage

![Test coverage for dice.py](img/coverage.png)

Figure 1. The coverage report shows that all lines in `dice.py` are executed by tests. No lines are left untested.

## Diagrams

```mermaid
classDiagram
    Hand *-- Die

    class Die {
        +int sides
        +int value
        +roll() int
    }

    class Hand {
        +list dice
        +roll() list
        +total() int
    }
```
---------------------------------------------------------------------------------------
```mermaid
flowchart TD
    A[Start] --> B[main]
    B --> C[Create Hand]
    C --> D[Roll dice]
    D --> E[Calculate total]
    E --> F[Print results]
    F --> G[End]
```
