
const API_BASE = "http://127.0.0.1:8000/api/";

let employees = [];

// Fetch employees from Django API
async function getEmployees() {
    try {
        const response = await fetch(API_BASE);

        if (!response.ok) {
            throw new Error("API request failed");
        }

        employees = await response.json();

        displayEmployees(employees);

    } catch (error) {
        console.error("Error:", error);
    }
}

// Display employee list
function displayEmployees(data) {
    const tableBody = document.getElementById(
        "employeeTableBody"
    );

    if (!tableBody) return;

    tableBody.innerHTML = "";

    if (data.length === 0) {
        tableBody.innerHTML = `
            <tr>
                <td colspan="5" class="text-center">
                    No employees found
                </td>
            </tr>
        `;
        return;
    }

    data.forEach(employee => {
        const row = document.createElement("tr");

        const values = [
            employee.id,
            employee.name,
            employee.email,
            employee.department,
            employee.salary
        ];

        values.forEach(value => {
            const cell = document.createElement("td");
            cell.textContent = value ?? "";
            row.appendChild(cell);
        });

        tableBody.appendChild(row);
    });
}

// Search employee by name or email
function searchEmployees() {
    const searchValue = document
        .getElementById("searchEmployee")
        .value.toLowerCase()
        .trim();

    const filteredEmployees = employees.filter(employee =>
        (employee.name || "").toLowerCase().includes(searchValue) ||
        (employee.email || "").toLowerCase().includes(searchValue)
    );

    displayEmployees(filteredEmployees);
}

// Page load
document.addEventListener("DOMContentLoaded", () => {

    getEmployees();

    document
        .getElementById("searchEmployee")
        ?.addEventListener("input", searchEmployees);

});
