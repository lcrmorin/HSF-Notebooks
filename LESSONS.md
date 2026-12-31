# Reading the course

Start with the [technical pre-course](PRECOURSE.md) if you need the numerical or
statistical background. Each technical lesson combines explanations, algorithms,
library use and worked examples. You can also open an [HSF chapter](README.md#main-hsf-course)
directly and follow its prerequisite links when a method is unfamiliar.

The [quick course table](INDEX.md) separates the two routes. **Main** takes you through the chapter sequence and the portfolio capstone. **Advanced** includes specialist applications and the six longer exercises. A Main lesson can also contain an Advanced section that you can return to later.

## Working through a lesson

Read the question and identify the inputs, units and assumptions before running
the calculation. Run the notebook from top to bottom, then use its figures and
tables to explain what changes across scenarios. Pause at each question to predict the sign, scale or shape of the result. In Chapter 16, attempt the numbered tasks before reading the matching solution parts. They are linked from their related chapters, with numbering
explained in [Chapter 16](README.md#chapter-16): **Exercise 5.2** is the second applied
exercise for Chapter 5. These numbers identify the longer applied exercises;
the short end-of-lesson review questions are separate.

Related topics may appear as named parts of one notebook. Each part states its own
inputs. A fitted value in one part is not automatically an input to the next.
Application-specific equations stay beside the financial or environmental model
that uses them. When a method benefits from being built step by step, the teaching
section defines a small implementation and compares it with QuantToolBox. Later
applications use the package function. Longer applied exercises stay in their own
notebooks.

Short checks guard quantities with a clear meaning, such as a probability sum,
a portfolio constraint or an accounting balance. Data sources and missing inputs
are described where they affect the interpretation.

Use the [shared setup](README.md#setup) to run the notebooks.

## Reading a comparison

Identify what stays fixed. The [four-asset example](https://lcrmorin.github.io/QuantToolBox/examples/mean_variance/) holds returns and covariance constant while changing the short-sale rule. [Chapter 3](README.md#chapter-3) asks how much of a change in holdings could follow from that rule alone. Use the same approach when comparing portfolios with different objectives. Keep the benchmark, units and decision dates visible.

## Writing up a decision

For the [portfolio capstone](notebooks/hsf/14_sustainable_portfolio_capstone.ipynb), submit a chart, one binding constraint and a short recommendation. State what was public when you made each decision. Keep benchmark and strategy costs comparable. For a ten-point assessment, allow two points for definitions and units, three for feasibility and timing, two for the chart and three for reasoning and limitations.
