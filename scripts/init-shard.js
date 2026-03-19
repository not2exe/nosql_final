sh.enableSharding("university");

const db = db.getSiblingDB("university");

db.createCollection("groups", {
  validator: {
    $jsonSchema: {
      bsonType: "object",
      required: ["_id", "name", "department", "course"],
      properties: {
        _id: { bsonType: "string" },
        name: { bsonType: "string" },
        department: { bsonType: "string" },
        course: { bsonType: "int", minimum: 1, maximum: 6 }
      }
    }
  }
});
print("Коллекция groups создана.");

db.createCollection("students", {
  validator: {
    $jsonSchema: {
      bsonType: "object",
      required: ["_id", "firstName", "lastName", "groupId", "enrollmentYear", "status"],
      properties: {
        _id: { bsonType: "string" },
        firstName: { bsonType: "string" },
        lastName: { bsonType: "string" },
        middleName: { bsonType: "string" },
        groupId: { bsonType: "string" },
        enrollmentYear: { bsonType: "int" },
        email: { bsonType: "string" },
        status: {
          bsonType: "string",
          enum: ["active", "graduated", "expelled", "academic_leave"]
        }
      }
    }
  }
});
db.students.createIndex({ groupId: 1 });
print("Коллекция students создана.");

db.createCollection("courses", {
  validator: {
    $jsonSchema: {
      bsonType: "object",
      required: ["_id", "code", "name", "credits", "department"],
      properties: {
        _id: { bsonType: "objectId" },
        code: { bsonType: "string" },
        name: { bsonType: "string" },
        credits: { bsonType: "int", minimum: 1, maximum: 10 },
        department: { bsonType: "string" },
        semester: { bsonType: "int", minimum: 1, maximum: 12 }
      }
    }
  }
});
db.courses.createIndex({ code: 1 }, { unique: true });
print("Коллекция courses создана.");

db.createCollection("teachers", {
  validator: {
    $jsonSchema: {
      bsonType: "object",
      required: ["_id", "firstName", "lastName", "department", "position"],
      properties: {
        _id: { bsonType: "objectId" },
        firstName: { bsonType: "string" },
        lastName: { bsonType: "string" },
        middleName: { bsonType: "string" },
        department: { bsonType: "string" },
        position: {
          bsonType: "string",
          enum: ["assistant", "lecturer", "senior_lecturer", "docent", "professor"]
        },
        email: { bsonType: "string" }
      }
    }
  }
});
print("Коллекция teachers создана.");

db.createCollection("grades", {
  validator: {
    $jsonSchema: {
      bsonType: "object",
      required: ["studentId", "courseId", "teacherId", "grade", "date", "semester"],
      properties: {
        studentId: { bsonType: "string" },
        courseId: { bsonType: "objectId" },
        teacherId: { bsonType: "objectId" },
        grade: { bsonType: "int", minimum: 2, maximum: 5 },
        date: { bsonType: "date" },
        semester: { bsonType: "int", minimum: 1, maximum: 12 }
      }
    }
  }
});
db.grades.createIndex({ studentId: 1 });
db.grades.createIndex({ courseId: 1 });
print("Коллекция grades создана.");

sh.shardCollection("university.students", { _id: "hashed" });
print("students шардирована по {_id: 'hashed'}");

sh.shardCollection("university.grades", { studentId: "hashed" });
print("grades шардирована по {studentId: 'hashed'}");

print("=== Инициализация БД university завершена ===");
