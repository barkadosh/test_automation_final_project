// Allure 3 configuration: https://allurereport.org/docs/v3/configure/
export default {
  name: process.env.REPORT_NAME || "Full Stack Test Automation",
  output: "./allure-report-3",
  plugins: {
    awesome: {
      options: {
        reportLanguage: "en",
        singleFile: true,
        // The platform and the tested part, conftest.py sets them (pytest_collection_modifyitems)
        groupBy: ["parentSuite", "suite"],
      },
    },
  },
};
