import axios from "axios";

const API_URL = "http://localhost:8000";

export async function convertFile(
  file: File,
  targetFormat: string
) {
  const formData = new FormData();

  formData.append(
    "file",
    file
  );

  formData.append(
    "target_format",
    targetFormat
  );

  const response =
    await axios.post(
      `${API_URL}/convert-file`,
      formData,
      {
        headers: {
          "Content-Type":
            "multipart/form-data",
        },
      }
    );

  return response.data;
}

export async function batchConvert(
  files: File[],
  targetFormat: string
) {

  const formData =
    new FormData();

  files.forEach(file => {

    formData.append(
      "files",
      file
    );

  });

  formData.append(
    "target_format",
    targetFormat
  );

  const response =
    await axios.post(
      `${API_URL}/batch-convert`,
      formData
    );

  return response.data;
}

export async function mergePDFs(
    files: File[]
) {

    const formData =
        new FormData();

    files.forEach(file => {

        formData.append(
            "files",
            file
        );

    });

    const response =
        await axios.post(
            `${API_URL}/merge-pdfs`,
            formData
        );

    return response.data;

}

export async function splitPDF(
    file: File
) {

    const formData =
        new FormData();

    formData.append(
        "file",
        file
    );

    const response =
        await axios.post(
            `${API_URL}/split-pdf`,
            formData
        );

    return response.data;

}

export async function compressPDF(
    file: File
) {

    const formData =
        new FormData();

    formData.append(
        "file",
        file
    );

    const response =
        await axios.post(
            `${API_URL}/compress-pdf`,
            formData
        );

    return response.data;

}

export async function extractPages(
    file: File
) {

    const formData =
        new FormData();

    formData.append(
        "file",
        file
    );

    const response =
        await axios.post(
            `${API_URL}/extract-pages`,
            formData
        );

    return response.data;

}