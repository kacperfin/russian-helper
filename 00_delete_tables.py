from database import engine
from models import Base

def main():
    Base.metadata.drop_all(bind=engine)

if __name__ == '__main__':
    main()