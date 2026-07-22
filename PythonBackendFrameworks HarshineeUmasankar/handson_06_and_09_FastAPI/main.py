from typing import Optional
from pydantic import BaseModel, EmailStr

from fastapi import (
    BackgroundTasks,
    Depends,
    FastAPI,
    HTTPException,
    Response,
    status,
)

from fastapi.security import (
    OAuth2PasswordBearer,
    OAuth2PasswordRequestForm,
)

from fastapi.middleware.cors import CORSMiddleware

from jose import JWTError, jwt
from datetime import datetime, timedelta


from sqlalchemy import (
    Boolean,
    Column,
    Integer,
    String,
    func,
    or_,
    select,
)
from sqlalchemy.ext.asyncio import (
    AsyncSession,
    async_sessionmaker,
    create_async_engine,
)
from sqlalchemy.orm import declarative_base

from schemas import (
    CourseCreate,
    CourseResponse,
    CourseUpdate,
)

from security import (
    get_password_hash,
    verify_password,
)

DATABASE_URL = "sqlite+aiosqlite:///./courses.db"
SECRET_KEY = "cts_super_secret_key"
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 30
engine = create_async_engine(DATABASE_URL, echo=True)

AsyncSessionLocal = async_sessionmaker(
    bind=engine,
    expire_on_commit=False,
)

Base = declarative_base()

oauth2_scheme = OAuth2PasswordBearer(
    tokenUrl="/api/v1/auth/login/"
)
class Course(Base):
    __tablename__ = "courses"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String)
    code = Column(String)
    credits = Column(Integer)
    department_id = Column(Integer)


class User(Base):
    __tablename__ = "users"

    id = Column(
        Integer,
        primary_key=True,
        index=True,
    )

    email = Column(
        String,
        unique=True,
        nullable=False,
    )

    hashed_password = Column(
        String,
        nullable=False,
    )

    is_active = Column(
        Boolean,
        default=True,
    )


class UserRegister(BaseModel):
    email: EmailStr
    password: str

app = FastAPI(
    title="Course Management API",
    description="RESTful Course Management API",
    version="1.0",
    contact={
        "name": "Harshinee",
        "email": "harshinee@example.com",
    },
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:3000"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
@app.on_event("startup")
async def startup():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)


async def get_db():
    async with AsyncSessionLocal() as session:
        yield session


def send_confirmation_email(student_email: str):
    print(f"Sending confirmation to {student_email}")


def error_response(code: str, message: str, field=None):
    return {
        "error": {
            "code": code,
            "message": message,
            "field": field,
        }
    }

def create_access_token(data: dict):

    to_encode = data.copy()

    expire = datetime.utcnow() + timedelta(
        minutes=ACCESS_TOKEN_EXPIRE_MINUTES
    )

    to_encode.update(
        {"exp": expire}
    )

    return jwt.encode(
        to_encode,
        SECRET_KEY,
        algorithm=ALGORITHM,
    )


async def get_current_user(

    token: str = Depends(
        oauth2_scheme
    ),

    db: AsyncSession = Depends(
        get_db
    ),

):

    credentials_exception = HTTPException(
        status_code=401,
        detail="Invalid or expired token",
    )

    try:

        payload = jwt.decode(
            token,
            SECRET_KEY,
            algorithms=[ALGORITHM],
        )

        email = payload.get("sub")

        if email is None:
            raise credentials_exception

    except JWTError:
        raise credentials_exception

    result = await db.execute(
        select(User).where(
            User.email == email
        )
    )

    user = result.scalar_one_or_none()

    if user is None:
        raise credentials_exception

    return user

@app.get("/")
async def root():
    return {"message": "API running"}


# URL Versioning
# Alternative strategy:
# Header Versioning using
# Accept: application/vnd.api+json;version=1


@app.post(
    "/api/v1/courses/",
    response_model=CourseResponse,
    status_code=status.HTTP_201_CREATED,
    tags=["Courses"],
)
async def create_course(
    course: CourseCreate,
    response: Response,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    new_course = Course(**course.model_dump())

    db.add(new_course)

    await db.commit()

    await db.refresh(new_course)

    response.headers["Location"] = f"/api/v1/courses/{new_course.id}/"

    return new_course


@app.get(
    "/api/v1/courses/",
    tags=["Courses"],
)
async def get_courses(
    page: int = 1,
    page_size: int = 2,
    search: Optional[str] = None,
    db: AsyncSession = Depends(get_db),
):

    query = select(Course)

    if search:
        query = query.where(
            or_(
                Course.name.ilike(f"%{search}%"),
                Course.code.ilike(f"%{search}%"),
            )
        )

    total = await db.execute(
        select(func.count()).select_from(query.subquery())
    )

    count = total.scalar()

    query = query.offset(
        (page - 1) * page_size
    ).limit(page_size)

    result = await db.execute(query)

    courses = result.scalars().all()

    next_url = None
    previous_url = None

    if page * page_size < count:
        next_url = (
            f"/api/v1/courses/?page={page+1}&page_size={page_size}"
        )

    if page > 1:
        previous_url = (
            f"/api/v1/courses/?page={page-1}&page_size={page_size}"
        )

    return {
        "count": count,
        "next": next_url,
        "previous": previous_url,
        "results": courses,
    }


@app.get(
    "/api/v1/courses/{course_id}",
    response_model=CourseResponse,
)
async def get_course(
    course_id: int,
    db: AsyncSession = Depends(get_db),
):
    result = await db.execute(
        select(Course).where(Course.id == course_id)
    )

    course = result.scalar_one_or_none()

    if course is None:
        raise HTTPException(
            status_code=404,
            detail=error_response(
                "NOT_FOUND",
                f"Course with id {course_id} does not exist",
            ),
        )

    return course


@app.put(
    "/api/v1/courses/{course_id}",
    response_model=CourseResponse,
)
async def update_course(
    course_id: int,
    course_data: CourseCreate,
    db: AsyncSession = Depends(get_db),
):
    result = await db.execute(
        select(Course).where(Course.id == course_id)
    )

    course = result.scalar_one_or_none()

    if course is None:
        raise HTTPException(
            status_code=404,
            detail=error_response(
                "NOT_FOUND",
                f"Course with id {course_id} does not exist",
            ),
        )

    course.name = course_data.name
    course.code = course_data.code
    course.credits = course_data.credits
    course.department_id = course_data.department_id

    await db.commit()

    await db.refresh(course)

    return course


@app.patch(
    "/api/v1/courses/{course_id}",
    response_model=CourseResponse,
)
async def patch_course(
    course_id: int,
    course_data: CourseUpdate,
    db: AsyncSession = Depends(get_db),
):
    result = await db.execute(
        select(Course).where(Course.id == course_id)
    )

    course = result.scalar_one_or_none()

    if course is None:
        raise HTTPException(
            status_code=404,
            detail=error_response(
                "NOT_FOUND",
                f"Course with id {course_id} does not exist",
            ),
        )

    updates = course_data.model_dump(exclude_unset=True)

    for key, value in updates.items():
        setattr(course, key, value)

    await db.commit()

    await db.refresh(course)

    return course


@app.delete(
    "/api/v1/courses/{course_id}",
    status_code=status.HTTP_204_NO_CONTENT,
)
async def delete_course(
    course_id: int,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    result = await db.execute(
        select(Course).where(Course.id == course_id)
    )

    course = result.scalar_one_or_none()

    if course is None:
        raise HTTPException(
            status_code=404,
            detail=error_response(
                "NOT_FOUND",
                f"Course with id {course_id} does not exist",
            ),
        )

    await db.delete(course)

    await db.commit()

    return

@app.post(
    "/api/v1/auth/register/",
    status_code=status.HTTP_201_CREATED,
)
async def register_user(
    user: UserRegister,
    response: Response,
    db: AsyncSession = Depends(get_db),
):

    result = await db.execute(
        select(User).where(
            User.email == user.email
        )
    )

    existing_user = result.scalar_one_or_none()

    if existing_user:

        raise HTTPException(
            status_code=409,
            detail="Email already registered",
        )

    hashed_password = get_password_hash(
        user.password
    )

    new_user = User(
        email=user.email,
        hashed_password=hashed_password,
        is_active=True,
    )

    db.add(new_user)

    await db.commit()

    await db.refresh(new_user)

    response.headers[
        "Location"
    ] = f"/api/v1/auth/register/{new_user.id}"

    return {
        "id": new_user.id,
        "email": new_user.email,
        "is_active": new_user.is_active,
    }

# OAuth2 Authorization Code Flow:
#
# 1. User logs into an authorization server.
# 2. User grants permission to the client application.
# 3. The authorization server returns an authorization code.
# 4. The client exchanges the code for an access token.
#
# This project uses a simpler JWT login flow where the user directly
# submits email and password to the API. After successful verification,
# the API immediately returns a JWT access token. OAuth2 is more secure
# for third-party applications because user credentials are never shared
# directly with the client application.
@app.post("/api/v1/auth/login/")
async def login(

    form_data: OAuth2PasswordRequestForm = Depends(),

    db: AsyncSession = Depends(get_db),

):

    result = await db.execute(
        select(User).where(
            User.email == form_data.username
        )
    )

    user = result.scalar_one_or_none()

    if (
        user is None
        or not verify_password(
            form_data.password,
            user.hashed_password,
        )
    ):

        raise HTTPException(
            status_code=401,
            detail="Incorrect email or password",
        )

    token = create_access_token(
        {
            "sub": user.email
        }
    )

    return {
        "access_token": token,
        "token_type": "bearer",
    }