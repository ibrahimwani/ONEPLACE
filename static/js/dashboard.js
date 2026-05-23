document.getElementById("home").addEventListener("click", () => showContent('home'));
const courses=document.getElementById("courses").addEventListener("click", () => showContent('courses'));
document.getElementById("archive").addEventListener("click", () => showContent('archive'));
document.getElementById("institute").addEventListener("click", () => showContent('institute'));
document.getElementById("profile").addEventListener("click", () => showContent('profile'));
document.getElementById("settings").addEventListener("click", () => showContent('settings'));
document.getElementById("logout").addEventListener("click", () => showContent('logout'));


// Course Card Logic
const dashboardCards = document.getElementById("dashboardCards");
const courseDetails = document.getElementById("courseDetails");
const chaptersContainer = document.getElementById("chaptersContainer");
const courseTitle = document.getElementById("courseTitle");
const backToCoursesBtn = document.getElementById("backToCoursesBtn");

// Add click listeners to all course cards
const courseCards = document.querySelectorAll(".course-card");
courseCards.forEach(card => {
  card.addEventListener("click", () => {
    const courseName = card.getAttribute("data-course");
    const courseId = card.getAttribute("data-id");
    courseTitle.innerText = courseName;
    
    // Hide main courses, show details
    dashboardCards.style.display = "none";
    courseDetails.style.display = "block";

    // Generate dynamic chapters by fetching from API
    chaptersContainer.innerHTML = "<p>Loading chapters...</p>";
    
    fetch(`/api/courses/${courseId}/chapters`)
      .then(response => response.json())
      .then(chapters => {
        chaptersContainer.innerHTML = "";
        if(chapters.length === 0) {
          chaptersContainer.innerHTML = "<p>No chapters available for this course yet.</p>";
          return;
        }
        
        chapters.forEach((chap, index) => {
          chaptersContainer.innerHTML += `
            <div class="cardChapters" id="chap${index}">
              <h3>${chap.title}</h3>
              <p>${chap.content}</p>
              <div class="chapterIcons">
                <i class="fa-solid fa-file-pdf"></i>
                <i class="fa-solid fa-image"></i>
                <i class="fa-solid fa-link"></i>
                <i class="fa-solid fa-circle-check mark-complete" style="color: grey; cursor: pointer;" title="Mark as complete"></i>
              </div>
            </div>
          `;
        });
        
        // Add listener to chapters for select dropdown
        const firstChapter = document.getElementById("chap0");
        if (firstChapter) {
          firstChapter.addEventListener("click", showtoggle);
        }
      })
      .catch(err => {
        chaptersContainer.innerHTML = "<p>Error loading chapters.</p>";
      });
  });
});

// Back Button Logic
backToCoursesBtn.addEventListener("click", () => {
  courseDetails.style.display = "none";
  dashboardCards.style.display = "flex";
  
  // Remove the dropdown if it was added
  const existingDropdown = document.querySelector(".chapterSelection");
  if (existingDropdown) {
    existingDropdown.remove();
  }
});

function showtoggle() {
  // Prevent adding multiple dropdowns
  if (document.querySelector(".chapterSelection")) return;
  
  courseDetails.insertAdjacentHTML('afterbegin', `
    <div class="chapterSelection">
        <select class="chapterSelectonButton">
          <option value="option1">Resource 1</option>
          <option value="option2">Resource 2</option>
          <option value="option3">Resource 3</option>
        </select>
        <div class="chapterIcons">
          <i class="fa-solid fa-file-pdf"></i>
          <i class="fa-solid fa-image"></i>
          <i class="fa-solid fa-link"></i>
        </div>
    </div>
  `);
}
function showContent(contentId) {
  const contentSections = document.querySelectorAll('[id$="-content"]');
  contentSections.forEach((section) => (section.style.display = "none"));
  document.getElementById(contentId + "-content").style.display = "block";

  if(contentId=="courses"){
    mainContent.style.cssText = "border: none; padding: 15px; padding-top: 0px";
  }else{
    mainContent.style.cssText= "border: solid; padding: 30px;";

  }
  const sidebarItems = document.querySelectorAll(".sidebar-item");
  sidebarItems.forEach((item) => item.classList.remove("active"));
  document.getElementById(contentId).classList.add("active");
}