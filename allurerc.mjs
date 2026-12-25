// Allure 3 configuration: https://allurereport.org/docs/v3/configure/
export default {
  name: "Full Stack Test Automation",
  output: "./allure-report-3",
  plugins: {
    awesome: { options: { reportLanguage: "en", singleFile: true } },
  },
};
