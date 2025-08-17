# Rain House

A simple OpenGL-based Python visualization that simulates rain falling on a house using PyOpenGL and GLUT. Some concepts of Geometric Transformation are also used.

## Features

- Animated rain drops with randomized positions and speeds
- A house with windows, door, and roof drawn using OpenGL primitives
- Keyboard controls to change background and rain color
- Special key controls to rotate the direction of the rain

![](https://github.com/salim-miah/Rain-House/blob/main/assets/rainhouse.gif)

## Requirements

- Python 3.x
- PyOpenGL
- PyOpenGL_accelerate (optional, for better performance)

Install dependencies with:

```sh
pip install PyOpenGL PyOpenGL_accelerate
```

## Usage

Run the main script:

```sh
python rainhouse.py
```

A window will open displaying the animated scene.

## Controls

- **W key**: Increase background and rain color brightness
- **S key**: Decrease background and rain color brightness
- **Left/Right Arrow keys**: Change the angle of the rain

## File Structure

- `rainhouse.py` - Main script containing the visualization logic
- `OpenGL/` - PyOpenGL package files (do not modify)

## License

See [LICENSE](LICENSE) for license