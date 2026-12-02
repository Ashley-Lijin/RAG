# Python for Scientific Computing

Scientists and engineers use Python as a shared notebook and as a glue language over mature numerical libraries. The interpreter is convenient. The speed comes from array libraries and solvers written in compiled languages.

## Arrays and numerics

NumPy arrays are contiguous (or strided) blocks of a single dtype. Operations broadcast over shape instead of looping in Python.

```python
import numpy as np

x = np.linspace(0.0, 2.0 * np.pi, 1_000)
y = np.sin(x) + 0.1 * np.random.default_rng(0).normal(size=x.shape)
```

Set a random generator explicitly (`np.random.default_rng(seed)`) so a figure or a simulation can be repeated. Prefer NumPy's vectorized ufuncs to Python loops. When a loop remains, Numba can compile a subset of Python to machine code.

**SciPy** adds special functions, optimization, integration, interpolation, sparse matrices, signal processing, and spatial algorithms. **SymPy** does symbolic algebra when you need an exact expression rather than a float.

## Domain stacks

- **Physics and astronomy:** Astropy, datasets in FITS and HDF5 (`h5py`).
- **Biology:** Biopython for sequences, scikit-bio, and Scanpy or AnnData for single-cell matrices.
- **Chemistry and materials:** ASE, pymatgen, RDKit for molecules.
- **Geospatial:** Shapely, GeoPandas, rasterio, xarray for labeled n-dimensional data such as climate grids.
- **Optimization and modeling:** CVXPY, Pyomo, and SciPy's `optimize` module.

xarray attaches dimension names and coordinates to arrays, which prevents the "which axis is time?" class of bugs in gridded data.

## Reproducibility

Scientific code is part of the method. A result other people can trust usually includes:

- The exact library versions (`uv.lock`, `conda-lock`, or an exported environment).
- The raw input, or a durable identifier for it, kept read-only.
- The script or notebook that builds every table and figure.
- A fixed random seed and a record of hardware when GPU numerics can differ.
- Tests on the units and shapes of physical quantities. `pint` or Astropy units catch adding meters to seconds.

HDF5, NetCDF, and Zarr store large arrays with metadata. Zarr works well when data must be read in chunks from cloud object storage.

## Performance without leaving Python

Profile before rewriting. `cProfile` and line profilers show whether time goes to Python loops, allocation, or a solver. Next steps, in order, are usually: vectorize, use a sparse or chunked format, call a SciPy routine, mark a hot function with Numba, or write a small extension in Rust or Cython. Plotting and file conversion should not be inside the inner solver loop.

Python will not replace a carefully written Fortran kernel on its own. It already wraps those kernels, which is why it is the layer most research groups share.
