import sys

from expenshare.repository.impl.alchemy.alchemy_engine import engine
from expenshare.repository.impl.alchemy.model import mapper_registry

# TODO: Implement this using migrations


def main():
    mapper_registry.metadata.create_all(engine)


if __name__ == "__main__":
    sys.exit(main())
