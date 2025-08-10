# Cellular Automata Method for Generating Random Cave-Like Levels

An implementation of a cellular automata algorithm for generating random cave-like structures, inspired by the classic RogueBasin approach.

1. ## Overview

This project implements a procedural map generation technique using cellular automata.
It starts from a random fill of a 2D grid and applies simple, repeatable rules to produce natural cave-shaped maps.

2. ## Background & Inspiration

This method is a well-known technique in procedural generation, particularly for roguelikes.
It is based on the 4–5 rule:


>   A cell becomes a wall if it is already a wall and has at least 4 neighboring walls,
    or if it is empty and has at least 5 neighboring walls.


After several iterations, random noise is reduced and smooth cave-like formations emerge.
For more details, see RogueBasin.

3. Installation

```sh
git clone https://github.com/LeCodeEtMoi/Cellular-Automata-Method-for-Generating-Random.git
cd Cellular-Automata-Method-for-Generating-Random
# Install dependencies or compile if required
```


4.Thanks

[Kenney](https://www.kenney.nl/) for assets
[RogueBasin — Cellular Automata Method for Generating Random Cave-Like Levels](https://www.roguebasin.com/index.php/Cellular_Automata_Method_for_Generating_Random_Cave-Like_Levels)