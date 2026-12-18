The tables give the initial state, next state indexed by accumulator and incoming bit, and energy indexed by final state. From the paper directory run

python -I -B anc/check.py

Expected output

4 transitions and 4 equality cases passed
altered transition rejected

The negative control changes the transition for two ones. The check uses the standard library only.
