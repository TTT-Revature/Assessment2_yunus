use mobile;

// Insert records
db.sessions.insertMany([
    {
        _id: 1,
        user_id: "U1",
        device: { os: "android", version: "14" },
        start: ISODate("2026-12-14T08:00:00Z"),
        end: ISODate("2026-12-14T08:25:00Z"),
        screens: ["home", "search", "product", "cart"],
        purchase: { amount: 1499 }
    },
    {
        _id: 2,
        user_id: "U2",
        device: { os: "ios", version: "17" },
        start: ISODate("2026-12-14T09:10:00Z"),
        end: ISODate("2026-12-14T09:14:00Z"),
        screens: ["home"]
    },
    {
        _id: 3,
        user_id: "U1",
        device: { os: "android", version: "14" },
        start: ISODate("2026-12-14T21:30:00Z"),
        end: ISODate("2026-12-14T21:50:00Z"),
        screens: ["home", "orders", "support"]
    },
    {
        _id: 4,
        user_id: "U3",
        device: { os: "web" },
        start: ISODate("2026-12-15T11:00:00Z"),
        end: ISODate("2026-12-15T11:45:00Z"),
        screens: ["home", "search", "product", "product", "cart", "checkout"],
        purchase: { amount: 3299 }
    },
    {
        _id: 5,
        user_id: "U2",
        device: { os: "ios", version: "17" },
        start: ISODate("2026-12-15T18:00:00Z"),
        end: null,
        screens: ["home", "search"]
    },
    {
        _id: 6,
        user_id: "U4",
        device: { os: "android", version: "13" },
        start: ISODate("2026-12-16T07:45:00Z"),
        end: ISODate("2026-12-16T07:47:00Z"),
        screens: ["home"]
    },
    {
        _id: 7,
        user_id: "U1",
        device: { os: "android", version: "14" },
        start: ISODate("2026-12-16T08:05:00Z"),
        end: ISODate("2026-12-16T08:30:00Z"),
        screens: ["home", "search", "product", "cart", "checkout"],
        purchase: { amount: 899 }
    }
]);

// Create an index to search sessions by user and start time
db.sessions.createIndex({ user_id: 1, start: -1 });



