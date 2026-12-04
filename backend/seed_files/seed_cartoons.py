from exts import db
from models import Chapter
from config import ProdConfig
from main import create_app
from sqlalchemy.exc import IntegrityError


app = create_app(ProdConfig)

def seed_cartoons():
    print('seeding Cartoons')
    chapter4b = db.session.get(Chapter, 5)
    chapter4b.quiz_blurb_img_url='https://evtds-seeds.s3.us-east-2.amazonaws.com/Steelworkers+Film+a+Titanic+Sunset.png'
    chapter5 = db.session.get(Chapter, 6)
    chapter5.quiz_blurb_img_url='https://evtds-seeds.s3.us-east-2.amazonaws.com/Comparativeadvantagecartoon1.png'
    chapter5a = db.session.get(Chapter, 7)
    chapter5a.quiz_blurb_img_url='https://evtds-seeds.s3.us-east-2.amazonaws.com/Castaway+Opportunity+Costs.png'
    chapter2_1 = db.session.get(Chapter, 8)
    chapter2_1.quiz_blurb_img_url='https://evtds-seeds.s3.us-east-2.amazonaws.com/Demand+cartoon.jpeg'
    chapter2_1a = db.session.get(Chapter, 9)
    chapter2_1a.quiz_blurb_img_url='https://evtds-seeds.s3.us-east-2.amazonaws.com/Shifts+to+demand.jpeg'
    chapter2_2 = db.session.get(Chapter, 10)
    chapter2_2.quiz_blurb_img_url='https://evtds-seeds.s3.us-east-2.amazonaws.com/supply+.png'
    chapter2_2a = db.session.get(Chapter, 11)
    chapter2_2a.quiz_blurb_img_url='https://evtds-seeds.s3.us-east-2.amazonaws.com/Shifts+to+supply.jpeg'
    chapter2_3 = db.session.get(Chapter, 12)
    chapter2_3.quiz_blurb_img_url='https://evtds-seeds.s3.us-east-2.amazonaws.com/equilibrium.jpeg'
    chapter2_6a = db.session.get(Chapter, 15)
    chapter2_6a.quiz_blurb_img_url='https://evtds-seeds.s3.us-east-2.amazonaws.com/Marginal+Benefit+and+Demand.jpeg'

    db.session.commit()

def main():
    with app.app_context():
        seed_cartoons()

if __name__=="__main__":
    try:
        main()
    except IntegrityError:
        db.session.rollback()
        print("There was an error seeding the database")