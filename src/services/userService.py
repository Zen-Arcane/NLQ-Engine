from ..models import user,region
from ..core.hashing import Hash

def home():
    return "home"

def register_user(request,db):
    new_user = user.User(name = request.name,username=request.username,
                         password=Hash.get_password_hash(request.password),email = request.email,role=request.role)
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    print(new_user)
    return new_user


def fetch_region(request,db):
    

    zone = db.query(region.Region).filter(region.Region.region_name == request.region_name).first()

    return zone.sales_reps
