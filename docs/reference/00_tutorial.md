# Structured records and multidimensional arrays

[Return to the lesson](../../notebooks/hsf/00_tutorial.ipynb).

### Optional reference: records and higher-dimensional arrays

Return here when an application needs nested records, reshaping or a grid of matrices. These examples are not prerequisites for the next topic.

### Struct arrays

A small list of per-record dicts, each holding scalar fields alongside
an array field -- a lightweight stand-in for a record/struct array.


```python
patients = [
    {
        "name": "John Doe",
        "billing": 127.00,
        "test": np.array([[79, 75, 73], [180, 178, 177.5], [220, 210, 205]]),
        "x": 1,
    },
    {
        "name": "Me",
        "billing": 17.00,
        "test": np.array([[-79, -75, 73], [180, 178, 177.5], [220, 210, 205]]),
        "x": 2,
    },
    {
        "name": "Other",
        "billing": 17.00,
        "test": np.array([[79, 5, 3], [18, 17, 17], [22, 21, 205]]),
        "x": 3,
    },
]
patients[0]
```

```text
{'name': 'John Doe',
 'billing': 127.0,
 'test': array([[ 79. ,  75. ,  73. ],
        [180. , 178. , 177.5],
        [220. , 210. , 205. ]]),
 'x': 1}
```

```python
patients[2]
```

```text
{'name': 'Other',
 'billing': 17.0,
 'test': array([[ 79,   5,   3],
        [ 18,  17,  17],
        [ 22,  21, 205]]),
 'x': 3}
```

```python
amount_due = patients[0]["billing"]

fig, ax = plt.subplots()
test = patients[0]["test"]
x_pos = np.arange(test.shape[0])
width = 0.8 / test.shape[1]
for j in range(test.shape[1]):
    ax.bar(x_pos + j * width, test[:, j], width)
ax.set_title(f"Test results for {patients[0]['name']}")
plt.show()

amount_due
```

![Structured records and multidimensional arrays](figures/00_tutorial-4-0.png)

```text
127.0
```

### N-D arrays: stacking, reshape, permute, eig, ndgrid

Stacking 2D arrays along a new axis with `np.stack(..., axis=2)`, then
reshaping, permuting axes, squeezing singleton dimensions, and taking an
eigendecomposition.


```python
r, c, n = 5, 10, 100
a = np.stack([rng.random((r, c)) for _ in range(n)], axis=2)
b = np.stack([a, a**2, -a], axis=3)

a[:, :, n - 1]
```

```text
array([[0.516 , 0.3327, 0.0773, 0.3129, 0.6218, 0.4943, 0.1315, 0.5709,
        0.2923, 0.2686],
       [0.3088, 0.687 , 0.664 , 0.0845, 0.2079, 0.5988, 0.087 , 0.7624,
        0.7426, 0.1792],
       [0.9863, 0.8091, 0.1167, 0.891 , 0.2896, 0.4737, 0.1392, 0.447 ,
        0.8198, 0.5656],
       [0.0742, 0.3199, 0.5436, 0.4464, 0.483 , 0.9935, 0.4943, 0.9813,
        0.0585, 0.8867],
       [0.4164, 0.859 , 0.9198, 0.5406, 0.1027, 0.3665, 0.0713, 0.818 ,
        0.9793, 0.6796]])
```

```python
b[:, :, n - 1, 2]
```

```text
array([[-0.516 , -0.3327, -0.0773, -0.3129, -0.6218, -0.4943, -0.1315,
        -0.5709, -0.2923, -0.2686],
       [-0.3088, -0.687 , -0.664 , -0.0845, -0.2079, -0.5988, -0.087 ,
        -0.7624, -0.7426, -0.1792],
       [-0.9863, -0.8091, -0.1167, -0.891 , -0.2896, -0.4737, -0.1392,
        -0.447 , -0.8198, -0.5656],
       [-0.0742, -0.3199, -0.5436, -0.4464, -0.483 , -0.9935, -0.4943,
        -0.9813, -0.0585, -0.8867],
       [-0.4164, -0.859 , -0.9198, -0.5406, -0.1027, -0.3665, -0.0713,
        -0.818 , -0.9793, -0.6796]])
```

```python
b.shape
```

```text
(5, 10, 100, 3)
```

```python
b.ndim
```

```text
4
```

```python
b[0, 0, 2, :]
```

```text
array([ 0.7892,  0.6229, -0.7892])
```

```python
x = np.arange(1, 101)
a = x[0:24].reshape(4, 3, 2, order="F")  # column-major reshape
a
```

```text
array([[[ 1, 13],
        [ 5, 17],
        [ 9, 21]],

       [[ 2, 14],
        [ 6, 18],
        [10, 22]],

       [[ 3, 15],
        [ 7, 19],
        [11, 23]],

       [[ 4, 16],
        [ 8, 20],
        [12, 24]]])
```

```python
np.transpose(a, (0, 2, 1))
```

```text
array([[[ 1,  5,  9],
        [13, 17, 21]],

       [[ 2,  6, 10],
        [14, 18, 22]],

       [[ 3,  7, 11],
        [15, 19, 23]],

       [[ 4,  8, 12],
        [16, 20, 24]]])
```

```python
b6 = a[0:1, :, :]
a = x[0:12].reshape(4, 3, order="F")
a
```

```text
array([[ 1,  5,  9],
       [ 2,  6, 10],
       [ 3,  7, 11],
       [ 4,  8, 12]])
```

```python
b6 = np.squeeze(b6)
b6
```

```text
array([[ 1, 13],
       [ 5, 17],
       [ 9, 21]])
```

```python
a = a[0:3, 0:3]
eigvals, eigvecs = np.linalg.eig(a)
eigvals, eigvecs
```

```text
(array([19.247, -1.247, -0.   ]),
 array([[ 0.4835,  0.8921,  0.4082],
        [ 0.5727,  0.2619, -0.8165],
        [ 0.662 , -0.3682,  0.4082]]))
```

```python
x1 = np.arange(-2 * np.pi, 0, np.pi / 10)
x2 = np.arange(2 * np.pi, 4 * np.pi, np.pi / 10)
x3 = np.arange(0, 2 * np.pi, np.pi / 10)
X1, X2, X3 = np.meshgrid(x1, x2, x3, indexing="ij")
z = X1 + np.exp(np.cos(2 * X2**2)) + np.sin(X3**3)

# A 2D slice through the volume at its midpoint
fig, ax = plt.subplots()
im = ax.imshow(z[:, :, z.shape[2] // 2], aspect="auto")
fig.colorbar(im)
plt.show()
```

![Structured records and multidimensional arrays](figures/00_tutorial-16-0.png)
