# Narration script - M3: Maxima and Minima

Voice: **Kokoro-82M (ONNX)**, preset `bm_george` (British English, synthetic - no real person is cloned), speed 1.0.
Mathematics is written the way it is *spoken* (e.g. "f of x comma y equals x squared plus y squared") so the TTS engine reads it correctly.
`documents/narration.json` is the single source: it drives the audio (`tools/make_audio.py`), the on-screen subtitles and this file.

## Scene 1 - Hook and Motivation  (25.9 s)

| # | time (s) | spoken text (TTS input) | on-screen subtitle |
|---|---|---|---|
| 1 | 0.8-6.4 | Stand in a mountain range and ask: where is the highest point, and where is the lowest? | Where is the highest point, and where is the lowest? |
| 2 | 6.9-11.4 | Engineers ask the same question about cost, stress, and energy. | Engineers ask the same question about cost, stress and energy. |
| 3 | 12.0-18.8 | We describe the landscape with a function of two variables: z equals f of x comma y. | A landscape is a function of two variables: z = f(x, y) |
| 4 | 19.3-24.7 | The numbers x and y fix a position on the ground; z is the height above it. | (x, y) fixes a position on the ground; z is the height above it. |

## Scene 2 - Critical Points and the Gradient  (44.4 s)

| # | time (s) | spoken text (TTS input) | on-screen subtitle |
|---|---|---|---|
| 1 | 0.8-11.3 | The partial derivative f sub x is the slope as we walk in the x direction, with y held fixed; f sub y is the slope in the y direction. | fₓ = slope walking in the x direction (y fixed); f_y = slope in the y direction. |
| 2 | 11.8-19.8 | Together they form the gradient: grad f equals partial f over partial x, comma, partial f over partial y. | The gradient collects both slopes. |
| 3 | 20.4-23.9 | The gradient points uphill, along the steepest ascent. | The gradient points uphill, along the steepest ascent. |
| 4 | 24.5-28.2 | Slide a point down this bowl, and watch its tangent plane. | Slide a point down the bowl and watch its tangent plane. |
| 5 | 28.7-33.7 | At the bottom the plane is horizontal, and the gradient is the zero vector. | At the bottom the tangent plane is horizontal and the gradient is zero. |
| 6 | 34.2-43.2 | So an interior critical point is where both first partial derivatives vanish, or where one fails to exist, as at the tip of a cone. | Critical point: both first partials vanish, or one does not exist (a cone's tip). |

## Scene 3 - Local Maxima, Minima and Saddle Points  (50.1 s)

| # | time (s) | spoken text (TTS input) | on-screen subtitle |
|---|---|---|---|
| 1 | 0.8-5.2 | Take f of x comma y equals x squared plus y squared. | f(x, y) = x² + y² |
| 2 | 5.8-12.1 | Both partial derivatives, two x and two y, vanish at the origin, where f equals zero. | fₓ = 2x and f_y = 2y both vanish at the origin, where f(0, 0) = 0. |
| 3 | 12.7-19.6 | Elsewhere x squared plus y squared is positive, so all nearby values are larger: a local minimum. | Elsewhere x² + y² > 0, so nearby values are larger: a local minimum. |
| 4 | 20.1-29.0 | Turn the bowl upside down, minus x squared minus y squared: nearby values are smaller, so the origin is a local maximum. | Flip it: −x² − y² ≤ 0 near the origin, so it is a local maximum. |
| 5 | 29.5-34.5 | Now take g of x comma y equals x squared minus y squared. | g(x, y) = x² − y² |
| 6 | 35.1-40.8 | Cut along the x axis, and the curve rises; cut along the y axis, and it falls. | Along the x axis the curve rises; along the y axis it falls. |
| 7 | 41.3-48.9 | Arbitrarily close to the origin are higher and lower values: it is a saddle point, neither maximum nor minimum. | Higher and lower values lie arbitrarily close: a saddle point. |

## Scene 4 - Contour Plots  (46.6 s)

| # | time (s) | spoken text (TTS input) | on-screen subtitle |
|---|---|---|---|
| 1 | 0.8-7.2 | A contour plot slices the surface at a constant height, z equals c, and looks straight down. | Slice the surface at a constant height z = c, then look straight down. |
| 2 | 7.7-11.4 | Each curve joins points where f has the same value. | Each curve joins points where f has the same value. |
| 3 | 12.0-19.6 | For the bowl, x squared plus y squared equals c gives circles around the origin, with values increasing outward. | x² + y² = c gives circles; values increase outward. |
| 4 | 20.1-23.7 | Closed loops that rise outward mark a local minimum. | Closed loops, rising outward: local minimum. |
| 5 | 24.2-30.2 | For the upside down bowl the circles remain, but the values fall outward: a local maximum. | Same circles, values falling outward: local maximum. |
| 6 | 30.8-39.3 | For the saddle, x squared minus y squared equals c gives hyperbolas, and level zero is two lines crossing at the origin. | x² − y² = c gives hyperbolas; level 0 is two crossing lines. |
| 7 | 39.9-45.4 | Crossing level curves, high on two sides and low on the other two, mark a saddle point. | Curves crossing, high on two sides and low on two: saddle point. |

## Scene 5 - Absolute Extrema  (84.4 s)

| # | time (s) | spoken text (TTS input) | on-screen subtitle |
|---|---|---|---|
| 1 | 0.8-10.8 | A local extremum is the largest or smallest value near a point; an absolute extremum is the largest or smallest value on the whole region. | Local: extreme near a point.  Absolute: extreme on the whole region. |
| 2 | 11.3-20.7 | Take f equals x to the fourth minus two x squared plus y to the fourth minus two y squared, on the square from minus two to two. | f = x⁴ − 2x² + y⁴ − 2y²  on  −2 ≤ x, y ≤ 2 |
| 3 | 21.2-34.1 | The first derivatives, four x times x squared minus one, and four y times y squared minus one, vanish when x and y are each zero or plus or minus one: nine critical points. | fₓ = 4x(x² − 1) = 0 and f_y = 4y(y² − 1) = 0 give nine critical points. |
| 4 | 34.7-43.0 | The second derivatives are twelve x squared minus four, twelve y squared minus four, and f sub x y equals zero. | fₓₓ = 12x² − 4,  f_yy = 12y² − 4,  fₓ_y = 0 |
| 5 | 43.5-50.7 | At the origin D is sixteen and f sub x x is negative: a local maximum, with value zero. | (0, 0): D = 16, fₓₓ < 0: local maximum, f = 0 |
| 6 | 51.2-60.6 | At plus or minus one, plus or minus one, D is sixty four and f sub x x is positive: local minima with value minus two. | (±1, ±1): D = 64, fₓₓ > 0: local minima, f = −2 |
| 7 | 61.2-65.5 | At the other four points D is minus thirty two: saddle points. | (0, ±1) and (±1, 0): D = −32: saddle points, f = −1 |
| 8 | 66.1-72.9 | But the region has a boundary. At every corner f equals sixteen, yet the gradient there is not zero. | At each corner f = 16, yet the gradient there is (24, 24), not zero. |
| 9 | 73.5-83.2 | Compare all candidates: the absolute maximum is sixteen at the four corners, and the absolute minimum is minus two. Always check the boundary. | Absolute maximum 16 at (±2, ±2); absolute minimum −2 at (±1, ±1). |

## Scene 6 - Worked Example, Summary and Credits  (75.2 s)

| # | time (s) | spoken text (TTS input) | on-screen subtitle |
|---|---|---|---|
| 1 | 0.8-9.1 | Let us apply the test to a new function: h of x comma y equals x cubed plus y cubed minus three x y. | h(x, y) = x³ + y³ − 3xy |
| 2 | 9.7-18.9 | Setting h sub x and h sub y to zero gives y equals x squared and x equals y squared, so x is zero or one. | h_x = 3x² − 3y = 0 and h_y = 3y² − 3x = 0 give y = x², x = y². |
| 3 | 19.4-23.7 | The critical points are zero comma zero and one comma one. | Critical points: (0, 0) and (1, 1) |
| 4 | 24.2-32.6 | Here h sub x x equals six x, h sub y y equals six y, and h sub x y equals minus three. | hₓₓ = 6x,  h_yy = 6y,  hₓ_y = −3 |
| 5 | 33.1-38.3 | At the origin D equals zero minus nine, which is negative: a saddle. | (0, 0): D = 0 − 9 = −9 < 0: saddle point |
| 6 | 38.8-48.5 | At one comma one, D is thirty six minus nine, which is twenty seven, and h sub x x is six: a local minimum, with value minus one. | (1, 1): D = 36 − 9 = 27 > 0, hₓₓ = 6 > 0: local minimum, h = −1 |
| 7 | 49.0-59.7 | In summary: D positive means a maximum or minimum, decided by the sign of f sub x x; D negative means a saddle; D zero, the test fails. | D > 0: max or min (sign of fₓₓ).  D < 0: saddle.  D = 0: inconclusive. |
| 8 | 60.2-66.2 | And on a closed region, list every candidate, including the boundary, and compare the values. | On a closed region: list every candidate, boundary included, and compare. |

**Total narration timeline: 326.7 s = 5:26.7**
