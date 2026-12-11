const path = require('node:path');
const fs = require('node:fs');
const h5p = require('@lumieducation/h5p-server');
const HtmlExporter = require('@lumieducation/h5p-html-exporter').default;

function previewTemplate(integration, scripts, styles, contentId) {
  const offline = {...integration, baseUrl: '.', url: '.', ajax: {setFinished: '', contentUserData: ''},
    saveFreq: false, libraryUrl: '', postUserStatistics: false};
  for (const item of Object.values(offline.contents)) item.contentUserData = [{state: 'RESET'}];
  const css = fs.readFileSync(path.join(__dirname, 'mobile.css'), 'utf8');
  return `<!doctype html><html lang="en" class="h5p-iframe"><head><meta charset="utf-8">
    <meta name="viewport" content="width=device-width,initial-scale=1">
    <title>Woodland Clinic · Why Am I Giving My Details Again?</title>
    <script>var H5PIntegration=${JSON.stringify(offline).replace(/</g,'\\u003c')};
    ${scripts}</script><style>${styles}</style><style>${css}</style></head>
    <body><div class="h5p-content lag" data-content-id="${contentId}"></div></body></html>`;
}

async function main() {
  const [input, output, environment = __dirname] = process.argv.slice(2);
  const cache = new h5p.fsImplementations.InMemoryStorage();
  const config = new h5p.H5PConfig(cache);
  await config.load();
  const user = {id: 'reviewer', name: 'Reviewer', type: 'local'};
  const libs = new h5p.fsImplementations.FileLibraryStorage(path.join(environment, 'unpacked'));
  const storage = new h5p.fsImplementations.FileContentStorage(path.join(environment, 'content-store'));
  const tmp = new h5p.fsImplementations.DirectoryTemporaryFileStorage(path.join(environment, 'temp-store'));
  const editor = new h5p.H5PEditor(cache, config, libs, storage, tmp);
  const imported = await editor.uploadPackage(path.resolve(input), user);
  const id = await editor.saveOrUpdateContent(undefined, imported.parameters, imported.metadata,
    'H5P.BranchingScenario 1.8', user);
  console.log('Imported and saved', imported.metadata.title);
  const exporter = new HtmlExporter(libs, storage, config, path.join(environment, 'core'),
    path.join(environment, 'editor'), previewTemplate);
  fs.writeFileSync(output, await exporter.createSingleBundle(id, user));
}
main().catch(error => {console.error(error); process.exitCode = 1;});
