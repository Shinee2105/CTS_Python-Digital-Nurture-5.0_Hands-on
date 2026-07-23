import { createSlice, createAsyncThunk } from "@reduxjs/toolkit";

export const fetchAllCourses = createAsyncThunk(
  "courses/fetchAll",
  async () => {
    const response = await fetch(
      "https://jsonplaceholder.typicode.com/posts"
    );

    if (!response.ok) {
      throw new Error("Failed to fetch courses");
    }

    const data = await response.json();

    return data.slice(0, 5).map((post, index) => ({
      id: post.id,
      name: post.title,
      code: `CS20${index + 1}`,
      credits: 4,
      grade: "A",
    }));
  }
);

const enrollmentSlice = createSlice({
  name: "enrollment",

  initialState: {
    enrolledCourses: [],
    courses: [],
    loading: false,
    error: null,
  },

  reducers: {
    enroll: (state, action) => {
      state.enrolledCourses.push(action.payload);
    },

    unenroll: (state, action) => {
      state.enrolledCourses = state.enrolledCourses.filter(
        (course) => course.id !== action.payload
      );
    },
  },

  extraReducers: (builder) => {
    builder
      .addCase(fetchAllCourses.pending, (state) => {
        state.loading = true;
        state.error = null;
      })

      .addCase(fetchAllCourses.fulfilled, (state, action) => {
        state.loading = false;
        state.courses = action.payload;
      })

      .addCase(fetchAllCourses.rejected, (state, action) => {
        state.loading = false;
        state.error =
          action.error.message || "Unable to load courses";
      });
  },
});

export const { enroll, unenroll } =
  enrollmentSlice.actions;

/* ---------- Selectors ---------- */

export const selectCourses = (state) =>
  state.enrollment.courses;

export const selectCoursesLoading = (state) =>
  state.enrollment.loading;

export const selectCoursesError = (state) =>
  state.enrollment.error;

export default enrollmentSlice.reducer;