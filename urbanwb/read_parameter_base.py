"""Backward-compatible parameter reader import."""

from urbanwb.config.base_reader import read_parameter_base

if __name__ == "__main__":
    import fire

    fire.Fire(read_parameter_base)
